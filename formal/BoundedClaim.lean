/-! A finite certificate can cover a bounded range without deciding recurrence. -/
namespace Eosphorus.BoundedClaim

structure IntervalCertificate where
  revision : Nat
  left : Nat
  right : Nat
  allPositionsChecked : Bool
  replayed : Bool
  assumptionsRecorded : Bool
deriving DecidableEq, Repr

def WarrantsInterval (c : IntervalCertificate) (revision left right : Nat) : Prop :=
  c.revision = revision ∧
  c.left ≤ left ∧
  right ≤ c.right ∧
  left ≤ right ∧
  c.allPositionsChecked = true ∧
  c.replayed = true ∧
  c.assumptionsRecorded = true

instance (c : IntervalCertificate) (revision left right : Nat) :
    Decidable (WarrantsInterval c revision left right) := by
  unfold WarrantsInterval
  infer_instance

theorem subinterval {c : IntervalCertificate} {revision a b u v : Nat}
    (covered : WarrantsInterval c revision a b)
    (insideLeft : a ≤ u) (insideRight : v ≤ b) (ordered : u ≤ v) :
    WarrantsInterval c revision u v := by
  rcases covered with ⟨rev, ca, bc, _, all, replay, assumptions⟩
  exact ⟨rev, Nat.le_trans ca insideLeft, Nat.le_trans insideRight bc, ordered,
    all, replay, assumptions⟩

theorem continuum_check_required {c : IntervalCertificate} {revision left right : Nat}
    (covered : WarrantsInterval c revision left right) :
    c.allPositionsChecked = true :=
  covered.2.2.2.2.1

theorem replay_required {c : IntervalCertificate} {revision left right : Nat}
    (covered : WarrantsInterval c revision left right) :
    c.replayed = true :=
  covered.2.2.2.2.2.1

theorem assumptions_required {c : IntervalCertificate} {revision left right : Nat}
    (covered : WarrantsInterval c revision left right) :
    c.assumptionsRecorded = true :=
  covered.2.2.2.2.2.2

inductive Extent where
  | bounded (left right : Nat)
  | recurring
deriving DecidableEq, Repr

def Supports (c : IntervalCertificate) (revision : Nat) : Extent → Prop
  | .bounded left right => WarrantsInterval c revision left right
  | .recurring => False

instance (c : IntervalCertificate) (revision : Nat) (extent : Extent) :
    Decidable (Supports c revision extent) := by
  cases extent <;> simp [Supports] <;> infer_instance

theorem finite_certificate_does_not_support_recurrence
    (c : IntervalCertificate) (revision : Nat) :
    ¬ Supports c revision .recurring := by
  simp [Supports]

def PrefixAgree (cutoff : Nat) (p q : Nat → Bool) : Prop :=
  ∀ n, n ≤ cutoff → p n = q n

def Recurs (p : Nat → Bool) : Prop :=
  ∀ cutoff, ∃ n, cutoff < n ∧ p n = true

def alwaysPass : Nat → Bool := fun _ => true

def finiteOnly (cutoff : Nat) : Nat → Bool :=
  fun n => decide (n ≤ cutoff)

/-- Every finite prefix is compatible both with perpetual later witnesses and
with no later witness.  The theorem is logical; it says nothing about the
frequency of any real event. -/
theorem same_prefix_opposite_recurrence (cutoff : Nat) :
    PrefixAgree cutoff alwaysPass (finiteOnly cutoff) ∧
    Recurs alwaysPass ∧
    ¬ Recurs (finiteOnly cutoff) := by
  constructor
  · intro n hn
    simp [alwaysPass, finiteOnly, hn]
  constructor
  · intro n
    exact ⟨n + 1, Nat.lt_succ_self n, rfl⟩
  · intro recurring
    obtain ⟨n, later, passes⟩ := recurring cutoff
    have notInside : ¬ n ≤ cutoff := Nat.not_le_of_lt later
    simp [finiteOnly, notInside] at passes

def EndpointsAgree (p q : Nat → Bool) : Prop :=
  p 0 = q 0 ∧ p 2 = q 2

def ThreePass (p : Nat → Bool) : Prop :=
  p 0 = true ∧ p 1 = true ∧ p 2 = true

def hiddenMiddle : Nat → Bool := fun n => if n = 1 then false else true

/-- Passing endpoints alone does not determine an interior point. -/
theorem same_endpoints_opposite_middle :
    EndpointsAgree alwaysPass hiddenMiddle ∧
    ThreePass alwaysPass ∧
    ¬ ThreePass hiddenMiddle := by
  simp [EndpointsAgree, ThreePass, alwaysPass, hiddenMiddle]

#print axioms subinterval
#print axioms continuum_check_required
#print axioms replay_required
#print axioms assumptions_required
#print axioms finite_certificate_does_not_support_recurrence
#print axioms same_prefix_opposite_recurrence
#print axioms same_endpoints_opposite_middle

end Eosphorus.BoundedClaim
