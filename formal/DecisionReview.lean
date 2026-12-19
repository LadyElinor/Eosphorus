import Std
namespace Eosphorus.DecisionReview

/-- Independent inclusive bounds on one clock. No claim about causality. -/
structure Window where
  lo : Nat
  hi : Nat
  valid : lo ≤ hi

def Fits (w : Window) (t : Nat) := w.lo ≤ t ∧ t ≤ w.hi

theorem certainly_before (r d : Window) :
    (∀ x y, Fits r x → Fits d y → x < y) ↔ r.hi < d.lo := by
  constructor
  · exact fun h => h r.hi d.lo ⟨r.valid, Nat.le_refl _⟩ ⟨Nat.le_refl _, d.valid⟩
  · rintro h x y ⟨_, hx⟩ ⟨hy, _⟩
    omega

theorem late_excludes_use (r d : Window) (late : d.hi < r.lo) :
    ¬ ∃ x y, Fits r x ∧ Fits d y ∧ x ≤ y := by
  rintro ⟨x,y,⟨hx,_⟩,⟨_,hy⟩,h⟩
  omega

/-- Identical observable bounds permit either value of the unobserved use bit. -/
def Compatible (r d : Window) (used : Bool) :=
  ∃ x y, Fits r x ∧ Fits d y ∧ (used = true → x ≤ y)

theorem prior_does_not_identify_use (r d : Window) (h : r.hi < d.lo) :
    Compatible r d true ∧ Compatible r d false := by
  constructor <;> exact ⟨r.hi,d.lo,⟨r.valid,Nat.le_refl _⟩,⟨Nat.le_refl _,d.valid⟩,fun _ => Nat.le_of_lt h⟩

/-- A claim identifier is distinct from the supplied event description.
    Natural-number labels model exact identities, not semantic resolution. -/
structure ClaimKey where
  actor : Nat
  action : Nat
  object : Nat
  occasion : Nat
  deriving DecidableEq

def IDConflict (support oppose : Nat → Prop) : Prop :=
  ∃ id, support id ∧ oppose id

def KeyConflict (key : Nat → ClaimKey) (support oppose : Nat → Prop) : Prop :=
  ∃ a b, support a ∧ oppose b ∧ key a = key b

theorem id_conflict_is_key_conflict {key : Nat → ClaimKey} {s o : Nat → Prop}
    (h : IDConflict s o) : KeyConflict key s o := by
  rcases h with ⟨i, hs, ho⟩
  exact ⟨i, i, hs, ho, rfl⟩

theorem unique_keys_prevent_split {key : Nat → ClaimKey} {s o : Nat → Prop}
    (unique : ∀ a b, key a = key b → a = b) :
    KeyConflict key s o ↔ IDConflict s o := by
  constructor
  · rintro ⟨a, b, hs, ho, heq⟩
    have hab := unique a b heq
    subst b
    exact ⟨a, hs, ho⟩
  · exact id_conflict_is_key_conflict

theorem duplicate_key_hides_conflict :
    KeyConflict (fun _ => ⟨1, 2, 3, 4⟩) (· = 0) (· = 1) ∧
      ¬ IDConflict (· = 0) (· = 1) := by
  constructor
  · exact ⟨0, 1, rfl, rfl, rfl⟩
  · rintro ⟨i, h0, h1⟩
    omega

theorem distinct_occasions_distinguish_keys (a v o t u : Nat) (diff : t ≠ u) :
    (⟨a, v, o, t⟩ : ClaimKey) ≠ ⟨a, v, o, u⟩ := by
  intro h
  exact diff (congrArg ClaimKey.occasion h)

#print axioms id_conflict_is_key_conflict
#print axioms unique_keys_prevent_split
#print axioms duplicate_key_hides_conflict
#print axioms distinct_occasions_distinguish_keys
#print axioms certainly_before
#print axioms late_excludes_use
#print axioms prior_does_not_identify_use
end Eosphorus.DecisionReview
