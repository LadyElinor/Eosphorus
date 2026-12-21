import Std

set_option autoImplicit false
namespace Eosphorus.AuditBinding

/-- Coordinates are supplied and resolved independently of the join. -/
structure Key where
  snapshot : Nat
  occurrence : Nat
  body : Nat
  deriving DecidableEq

structure Audit where
  key : Key
  rule : Nat
  scaffold : Bool
  gap : Bool
  deriving DecidableEq

def bound (k : Key) (rule : Nat) (a : Audit) : Prop :=
  k = a.key ∧ rule = a.rule

theorem bound_body (k : Key) (rule : Nat) (a : Audit) (h : bound k rule a) :
    k.body = a.key.body := congrArg Key.body h.1

theorem bound_snapshot (k : Key) (rule : Nat) (a : Audit) (h : bound k rule a) :
    k.snapshot = a.key.snapshot := congrArg Key.snapshot h.1

theorem bound_rule (k : Key) (rule : Nat) (a : Audit) (h : bound k rule a) :
    rule = a.rule := h.2

theorem distinct_occurrence_no_reuse (k l : Key) (rule : Nat) (a : Audit)
    (h : k.occurrence ≠ l.occurrence)
    (hk : bound k rule a) (hl : bound l rule a) : False :=
  h (congrArg Key.occurrence (hk.1.trans hl.1.symm))

/-- A checked selection from supplied rows. This is presence, not uniqueness
    or a theorem that the finite register includes all relevant records. -/
def supplied (rows : List Audit) (k : Key) (rule : Nat) : Prop :=
  ∃ a, a ∈ rows ∧ bound k rule a

theorem supplied_swap (a b : Audit) (rest : List Audit) (k : Key) (rule : Nat) :
    supplied (a :: b :: rest) k rule ↔ supplied (b :: a :: rest) k rule := by
  constructor
  · rintro ⟨x, hx, hb⟩
    refine ⟨x, ?_, hb⟩
    simp only [List.mem_cons] at hx ⊢
    rcases hx with h | h | h
    · exact Or.inr (Or.inl h)
    · exact Or.inl h
    · exact Or.inr (Or.inr h)
  · rintro ⟨x, hx, hb⟩
    refine ⟨x, ?_, hb⟩
    simp only [List.mem_cons] at hx ⊢
    rcases hx with h | h | h
    · exact Or.inr (Or.inl h)
    · exact Or.inl h
    · exact Or.inr (Or.inr h)

def a : Key := ⟨1, 1, 10⟩
def b : Key := ⟨1, 2, 20⟩
def x : Audit := ⟨a, 7, false, true⟩
def y : Audit := ⟨b, 7, true, false⟩

def aligned (k l : Key) (rule : Nat) (r s : Audit) : Prop :=
  bound k rule r ∧ bound l rule s

theorem reversed_positional_failure :
    ([x,y] : List Audit).length = [y,x].length ∧
    aligned a b 7 x y ∧ ¬ aligned a b 7 y x := by
  simp [aligned, bound, a, b, x, y]

theorem stale_body_fails :
    ¬ bound { a with body := 11 } 7 x := by
  simp [bound, a, x]

theorem wrong_rule_fails : ¬ bound a 8 x := by
  simp [bound, a, x]

/-- Same export, distinct input scope; observed output alone cannot certify
    full presence of the declared inputs. -/
def covered (keys : List Key) (rows : List Audit) (rule : Nat) : Prop :=
  ∀ k, k ∈ keys → supplied rows k rule

theorem same_output_different_coverage :
    covered [a] [x] 7 ∧ ¬ covered [a,b] [x] 7 := by
  constructor
  · intro k hk
    simp only [List.mem_singleton] at hk
    subst k
    exact ⟨x, by simp, by simp [bound, x]⟩
  · intro h
    obtain ⟨r, hr, hb⟩ := h b (by simp)
    simp only [List.mem_singleton] at hr
    subst r
    have eq := congrArg Key.occurrence hb.1
    simp [a, b, x] at eq

#print axioms bound_body
#print axioms bound_snapshot
#print axioms bound_rule
#print axioms distinct_occurrence_no_reuse
#print axioms supplied_swap
#print axioms reversed_positional_failure
#print axioms stale_body_fails
#print axioms wrong_rule_fails
#print axioms same_output_different_coverage

end Eosphorus.AuditBinding
