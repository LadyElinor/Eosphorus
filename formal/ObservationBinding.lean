/-! Requested inputs and final labels do not identify applied inputs or times. -/
namespace Eosphorus.ObservationBinding

structure InputReceipt where
  requestedInput : Nat
  appliedInput : Nat
  requestedAvailable : Bool
  fallbackUsed : Bool
  appliedDigestBound : Bool
deriving DecidableEq, Repr

def RequestedInputApplied (r : InputReceipt) : Prop :=
  r.requestedAvailable = true ∧
  r.fallbackUsed = false ∧
  r.appliedInput = r.requestedInput ∧
  r.appliedDigestBound = true

instance (r : InputReceipt) : Decidable (RequestedInputApplied r) := by
  unfold RequestedInputApplied
  infer_instance

theorem requested_availability_required {r : InputReceipt}
    (bound : RequestedInputApplied r) :
    r.requestedAvailable = true :=
  bound.1

theorem no_fallback_required {r : InputReceipt}
    (bound : RequestedInputApplied r) :
    r.fallbackUsed = false :=
  bound.2.1

theorem applied_identity_required {r : InputReceipt}
    (bound : RequestedInputApplied r) :
    r.appliedInput = r.requestedInput :=
  bound.2.2.1

theorem applied_digest_required {r : InputReceipt}
    (bound : RequestedInputApplied r) :
    r.appliedDigestBound = true :=
  bound.2.2.2

def Output (operation : Nat → Nat) (r : InputReceipt) : Nat :=
  operation r.appliedInput

/-- Different requested labels can accompany one applied fallback and output. -/
theorem different_requests_same_applied_output (operation : Nat → Nat) :
    let first : InputReceipt := ⟨7, 0, false, true, true⟩
    let second : InputReceipt := ⟨8, 0, false, true, true⟩
    first.requestedInput ≠ second.requestedInput ∧
    first.appliedInput = second.appliedInput ∧
    Output operation first = Output operation second ∧
    ¬ RequestedInputApplied first ∧
    ¬ RequestedInputApplied second := by
  simp [Output, RequestedInputApplied]

structure MetricReceipt where
  observedAt : Nat
  targetAt : Nat
  value : Nat
  unchangedAfterObservation : Bool
deriving DecidableEq, Repr

def WarrantsTargetValue (r : MetricReceipt) : Prop :=
  r.observedAt ≤ r.targetAt ∧
  (r.observedAt = r.targetAt ∨ r.unchangedAfterObservation = true)

instance (r : MetricReceipt) : Decidable (WarrantsTargetValue r) := by
  unfold WarrantsTargetValue
  infer_instance

theorem earlier_sample_requires_stability {r : MetricReceipt}
    (warranted : WarrantsTargetValue r)
    (earlier : r.observedAt < r.targetAt) :
    r.unchangedAfterObservation = true := by
  rcases warranted.2 with exact | stable
  · exact False.elim (Nat.ne_of_lt earlier exact)
  · exact stable

def sameAtOne : Nat → Nat
  | 0 => 0
  | 1 => 7
  | _ => 9

def changesAfterOne : Nat → Nat
  | 0 => 0
  | 1 => 7
  | _ => 11

/-- One observation can fit opposite later values.  This is a logical
countermodel, not a claim about any particular simulator or institution. -/
theorem same_sample_opposite_target :
    sameAtOne 1 = changesAfterOne 1 ∧
    sameAtOne 2 ≠ changesAfterOne 2 := by
  decide

#print axioms requested_availability_required
#print axioms no_fallback_required
#print axioms applied_identity_required
#print axioms applied_digest_required
#print axioms different_requests_same_applied_output
#print axioms earlier_sample_requires_stability
#print axioms same_sample_opposite_target

end Eosphorus.ObservationBinding
