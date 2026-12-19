import Std

namespace Eosphorus.RecusalScope

/-- One checked decisive stage of one specified matter/revision/window.
    Controllers are supplied effective controllers, not inferred affiliations.
    Testimony and ordinary consultation need not be decisive stages. -/
structure StageRecord where
  stage : Nat
  signer : Nat
  controllers : List Nat
  verified : Bool
  deriving DecidableEq, Repr

def eligible (required barred : List Nat) (r : StageRecord) : Bool :=
  decide (r.stage ∈ required ∧ r.signer ∉ barred ∧ r.verified = true) &&
    r.controllers.all (fun p => decide (p ∉ barred))

def cleared (inventoryChecked : Bool) (required barred : List Nat)
    (rows : List StageRecord) : Bool :=
  inventoryChecked && (rows.all (eligible required barred) &&
    required.all (fun stage => rows.any (fun r => r.stage == stage)))

theorem eligible_scope (required barred : List Nat) (r : StageRecord)
    (h : eligible required barred r = true) :
    r.stage ∈ required ∧ r.signer ∉ barred ∧ r.verified = true ∧
      (∀ p ∈ r.controllers, p ∉ barred) := by
  simp only [eligible, Bool.and_eq_true, decide_eq_true_eq, List.all_eq_true] at h
  exact ⟨h.1.1, h.1.2.1, h.1.2.2, h.2⟩

theorem cleared_scope (checked : Bool) (required barred : List Nat)
    (rows : List StageRecord) (r : StageRecord) (mem : r ∈ rows)
    (h : cleared checked required barred rows = true) :
    r.stage ∈ required ∧ r.signer ∉ barred ∧ r.verified = true ∧
      (∀ p ∈ r.controllers, p ∉ barred) := by
  simp only [cleared, Bool.and_eq_true, List.all_eq_true] at h
  exact eligible_scope required barred r (h.2.1 r mem)

theorem cleared_covers_stage (checked : Bool) (required barred : List Nat)
    (rows : List StageRecord) (stage : Nat) (mem : stage ∈ required)
    (h : cleared checked required barred rows = true) :
    ∃ r ∈ rows, r.stage = stage := by
  simp only [cleared, Bool.and_eq_true, List.all_eq_true, List.any_eq_true] at h
  obtain ⟨r, hr, he⟩ := h.2.2 stage mem
  exact ⟨r, hr, by simpa using he⟩

theorem known_barred_controller_blocks (checked : Bool) (required barred : List Nat)
    (rows : List StageRecord) (r : StageRecord) (p : Nat)
    (hr : r ∈ rows) (hp : p ∈ r.controllers) (hb : p ∈ barred) :
    cleared checked required barred rows = false := by
  cases h : cleared checked required barred rows with
  | false => rfl
  | true => exact False.elim ((cleared_scope checked required barred rows r hr h).2.2.2 p hp hb)

theorem unchecked_never_clears (required barred : List Nat) (rows : List StageRecord) :
    cleared false required barred rows = false := by rfl

def independent : List StageRecord := [⟨0,2,[2],true⟩,⟨1,3,[3],true⟩]
def retainedControl : List StageRecord := [⟨0,2,[1,2],true⟩,⟨1,3,[3],true⟩]

/-- The visible signing record is identical even if a barred person retains
    decisive control over the criteria. -/
def signingSummary (rs : List StageRecord) : List (Nat × Nat × Bool) :=
  rs.map fun r => (r.stage,r.signer,r.verified)

theorem same_signatures_different_recusal :
    signingSummary independent = signingSummary retainedControl ∧
    cleared true [0,1] [1] independent = true ∧
    cleared true [0,1] [1] retainedControl = false := by decide

theorem no_signing_classifier (classify : List (Nat × Nat × Bool) → Bool)
    (a : classify (signingSummary independent) = cleared true [0,1] [1] independent)
    (b : classify (signingSummary retainedControl) = cleared true [0,1] [1] retainedControl) : False := by
  obtain ⟨same, yes, no⟩ := same_signatures_different_recusal
  rw [yes] at a
  rw [no, ← same, a] at b
  cases b

theorem missing_or_disputed_stage :
    cleared true [0,1] [1] [⟨1,3,[3],true⟩] = false ∧
    cleared true [0,1] [1] [⟨0,2,[2],false⟩,⟨1,3,[3],true⟩] = false ∧
    cleared true [] [1] [] = true := by decide

#print axioms eligible_scope
#print axioms cleared_scope
#print axioms cleared_covers_stage
#print axioms known_barred_controller_blocks
#print axioms unchecked_never_clears
#print axioms same_signatures_different_recusal
#print axioms no_signing_classifier
#print axioms missing_or_disputed_stage
end Eosphorus.RecusalScope
