import Std

set_option autoImplicit false
namespace Eosphorus.LossAllocation

/-- Two stipulated, equally weighted states. All amounts have a common
    monetary basis. Support is a nonrepayable transfer in that state;
    the same premium for this action is paid in either state. -/
structure Action where
  good : Int
  bad : Int
  goodSupport : Nat
  badSupport : Nat
  fee : Nat

def baseScore (a : Action) : Int := a.good + a.bad
def netTransferScore (a : Action) : Int :=
  (a.goodSupport : Int) + (a.badSupport : Int) - 2 * (a.fee : Int)
def supportedScore (a : Action) : Int :=
  baseScore a + netTransferScore a

/-- Scores are twice the equal-weight expectation, not estimates of
    actual likelihood or social welfare. -/
def reversal (safe risky : Action) : Prop :=
  baseScore risky < baseScore safe ∧ supportedScore safe < supportedScore risky

instance (safe risky : Action) : Decidable (reversal safe risky) := by
  unfold reversal
  infer_instance

theorem reversal_iff (safe risky : Action) :
    reversal safe risky ↔
      baseScore risky < baseScore safe ∧
        baseScore safe - baseScore risky <
          netTransferScore risky - netTransferScore safe := by
  unfold reversal supportedScore
  omega

theorem equal_net_transfer_preserves_order (a b : Action)
    (h : netTransferScore a = netTransferScore b) :
    supportedScore a < supportedScore b ↔ baseScore a < baseScore b := by
  unfold supportedScore
  omega

theorem reversal_requires_larger_net_support (safe risky : Action)
    (h : reversal safe risky) :
    netTransferScore safe < netTransferScore risky := by
  have facts := (reversal_iff safe risky).mp h
  omega

theorem no_reversal_if_gap_not_exceeded (safe risky : Action)
    (h : netTransferScore risky - netTransferScore safe ≤
      baseScore safe - baseScore risky) : ¬ reversal safe risky := by
  intro r
  have facts := (reversal_iff safe risky).mp r
  omega

def addFee (a : Action) (k : Nat) : Action := { a with fee := a.fee + k }

theorem common_fee_preserves_supported_order (a b : Action) (k : Nat) :
    supportedScore (addFee a k) < supportedScore (addFee b k) ↔
      supportedScore a < supportedScore b := by
  simp [supportedScore, baseScore, netTransferScore, addFee] <;> omega

def safe : Action := ⟨8, 8, 0, 0, 0⟩
def uninsured : Action := ⟨20, -10, 0, 0, 0⟩
def guaranteed : Action := ⟨20, -10, 0, 10, 0⟩
def priced : Action := addFee guaranteed 5

/-- Same successful outcome and its transfer/fee receipt, even including
    the pre-support payoff. It does not reveal the adverse-state terms. -/
def goodReceipt (a : Action) : Int × Nat × Nat :=
  (a.good, a.goodSupport, a.fee)

theorem same_good_receipt_opposite_reversal :
    goodReceipt uninsured = goodReceipt guaranteed ∧
      ¬ reversal safe uninsured ∧ reversal safe guaranteed := by decide

theorem no_good_receipt_only_classifier (f : Int × Nat × Nat → Bool)
    (correct : ∀ a, f (goodReceipt a) = decide (reversal safe a)) : False := by
  have h₁ : f (20, 0, 0) = false := correct uninsured
  have h₂ : f (20, 0, 0) = true := correct guaranteed
  cases h₁.symm.trans h₂

theorem premium_can_restore_order :
    reversal safe guaranteed ∧
      netTransferScore priced = 0 ∧
      supportedScore priced < supportedScore safe := by decide

theorem tie_is_not_strict_reversal :
    supportedScore (addFee guaranteed 2) = supportedScore safe ∧
      ¬ reversal safe (addFee guaranteed 2) := by decide

#print axioms reversal_iff
#print axioms equal_net_transfer_preserves_order
#print axioms reversal_requires_larger_net_support
#print axioms no_reversal_if_gap_not_exceeded
#print axioms common_fee_preserves_supported_order
#print axioms same_good_receipt_opposite_reversal
#print axioms no_good_receipt_only_classifier
#print axioms premium_can_restore_order
#print axioms tie_is_not_strict_reversal
end Eosphorus.LossAllocation
