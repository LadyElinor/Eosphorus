/-! CARE-006. Compare two answers to an optional request with the same
underlying entitlement. A unit is a usable hour of the promised service. -/
set_option autoImplicit false
namespace Eosphorus.Refusal

structure Request where
  person : Nat
  owed : Nat
  deriving DecidableEq

/-- The optional answer is visible at assessment. The award desk sees
only the recorded assessment. Either stage can reduce service. -/
structure Policy where
  assess : Request → Bool → Nat
  award : Nat → Nat
  deliver : Request → Bool → Nat → Nat

def offer (p : Policy) (r : Request) (yes : Bool) : Nat :=
  p.award (p.assess r yes)

def received (p : Policy) (r : Request) (yes : Bool) : Nat :=
  p.deliver r yes (offer p r yes)

def Protected (p : Policy) (r : Request) : Prop :=
  ∀ yes, r.owed ≤ received p r yes

theorem equal_assessments_equal_offers (p : Policy) (r : Request)
    (same : p.assess r false = p.assess r true) :
    offer p r false = offer p r true := congrArg p.award same

/-- The only observation is the favorable branch. To carry a lower bound
back to refusal, justify both the assessment and delivery comparisons. -/
theorem transfer_floor (p : Policy) (r : Request)
    (same : p.assess r false = p.assess r true)
    (service : ∀ n, p.deliver r false n ≥ p.deliver r true n)
    (kept : r.owed ≤ received p r true) : Protected p r := by
  intro yes
  cases yes with
  | true => exact kept
  | false =>
    unfold received
    rw [equal_assessments_equal_offers p r same]
    exact Nat.le_trans kept (service _)

theorem locate_shortfall (p : Policy) (r : Request)
    (kept : r.owed ≤ received p r true) (short : received p r false < r.owed) :
    p.assess r false ≠ p.assess r true ∨
      p.deliver r false (offer p r true) < p.deliver r true (offer p r true) := by
  by_cases same : p.assess r false = p.assess r true
  · right
    unfold received at short
    rw [equal_assessments_equal_offers p r same] at short
    exact Nat.lt_of_lt_of_le short kept
  · exact Or.inl same

def intact : Policy := ⟨fun r _ => r.owed, id, fun _ _ n => n⟩
def downgrade : Policy := {intact with assess := fun r yes => if yes then r.owed else 0}
def cancel : Policy := {intact with deliver := fun _ yes n => if yes then n else 0}

/-- Even an observer with the entire offer schedule and all affirmative
deliveries cannot recover whether the refusal branch was protected. -/
theorem offers_cannot_certify (r : Request) (positive : 0 < r.owed) :
    ¬ ∃ judge : (Bool → Nat) → Nat → Prop, ∀ p : Policy,
      judge (offer p r) (received p r true) ↔ Protected p r := by
  rintro ⟨judge, accurate⟩
  have ok : Protected intact r := fun _ => Nat.le_refl _
  have mistaken : Protected cancel r := (accurate cancel).mp ((accurate intact).mpr ok)
  exact Nat.not_le_of_gt positive (mistaken false)

end Eosphorus.Refusal
#print axioms Eosphorus.Refusal.equal_assessments_equal_offers
#print axioms Eosphorus.Refusal.transfer_floor
#print axioms Eosphorus.Refusal.locate_shortfall
#print axioms Eosphorus.Refusal.offers_cannot_certify
