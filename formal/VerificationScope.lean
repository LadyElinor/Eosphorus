import Std

set_option autoImplicit false
namespace Eosphorus.VerificationScope

/-- A supplied receipt is indexed by revision and exact target.  The model does
not authenticate any field or invoke a proof kernel. -/
structure Receipt where
  revision : Nat
  target : Nat
  built : Bool
  replayed : Bool
deriving DecidableEq, Repr

def Verifies (receipt : Receipt) (revision target : Nat) : Prop :=
  receipt.revision = revision ∧ receipt.target = target ∧
  receipt.built = true ∧ receipt.replayed = true

instance (receipt : Receipt) (revision target : Nat) :
    Decidable (Verifies receipt revision target) := by
  unfold Verifies
  infer_instance

theorem exact_receipt_verifies (revision target : Nat) :
    Verifies ⟨revision, target, true, true⟩ revision target := by
  simp [Verifies]

theorem target_mismatch_blocks {receipt : Receipt} {revision target : Nat}
    (mismatch : receipt.target ≠ target) : ¬ Verifies receipt revision target := by
  intro verified
  exact mismatch verified.2.1

/-- A valid receipt for one dependency need not verify its consumer. -/
theorem dependency_receipt_does_not_transfer :
    ∃ receipt : Receipt,
      Verifies receipt 7 10 ∧ ¬ Verifies receipt 7 20 := by
  exact ⟨⟨7, 10, true, true⟩, by decide, by decide⟩

structure Run where
  exitCode : Nat
  receipts : List Receipt
deriving DecidableEq, Repr

def HasVerified (run : Run) (revision target : Nat) : Prop :=
  ∃ receipt ∈ run.receipts, Verifies receipt revision target

/-- A larger run can exit nonzero after producing a supplied exact-target
receipt.  This possibility neither authenticates nor invalidates the receipt. -/
theorem failed_run_can_contain_verified_target :
    ∃ run : Run, run.exitCode ≠ 0 ∧ HasVerified run 7 20 := by
  refine ⟨⟨137, [⟨7, 20, true, true⟩]⟩, by decide, ?_⟩
  exact ⟨⟨7, 20, true, true⟩, by simp, by decide⟩

structure Timing where
  separate : Nat
  bundle : Nat
deriving DecidableEq, Repr

def BundleFaster (timing : Timing) : Prop :=
  timing.bundle < timing.separate

instance (timing : Timing) : Decidable (BundleFaster timing) := by
  unfold BundleFaster
  infer_instance

/-- The measured ordering can reverse when the workload changes. -/
theorem workload_order_can_reverse :
    ∃ cold incremental : Timing,
      BundleFaster cold ∧ ¬ BundleFaster incremental := by
  exact ⟨⟨1884, 620⟩, ⟨818, 939⟩, by decide, by decide⟩

#print axioms exact_receipt_verifies
#print axioms target_mismatch_blocks
#print axioms dependency_receipt_does_not_transfer
#print axioms failed_run_can_contain_verified_target
#print axioms workload_order_can_reverse

end Eosphorus.VerificationScope
