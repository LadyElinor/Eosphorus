namespace Eosphorus.ArtifactAdmission

/-- A manifest state uses supplied identifiers.  No cryptographic property is
inferred from membership in any list. -/
structure ManifestState where
  declared : List Nat
  available : List Nat
  verified : List Nat
deriving DecidableEq, Repr

def AvailableComplete (state : ManifestState) : Prop :=
  ∀ artifact, artifact ∈ state.declared → artifact ∈ state.available

def VerifiedComplete (state : ManifestState) : Prop :=
  ∀ artifact, artifact ∈ state.declared → artifact ∈ state.verified

def VerificationSound (state : ManifestState) : Prop :=
  ∀ artifact, artifact ∈ state.verified → artifact ∈ state.available

theorem verified_complete_requires_availability
    {state : ManifestState}
    (sound : VerificationSound state)
    (complete : VerifiedComplete state) :
    AvailableComplete state := by
  intro artifact declared
  exact sound artifact (complete artifact declared)

/-- Naming a missing artifact and even supplying an identifier for it does not
place it in the available set. -/
theorem declared_identifier_does_not_supply_payload :
    ∃ state : ManifestState,
      2 ∈ state.declared ∧ 2 ∈ state.verified ∧
      2 ∉ state.available ∧ ¬ AvailableComplete state := by
  refine ⟨⟨[1, 2], [1], [1, 2]⟩, by simp, by simp, by simp, ?_⟩
  intro complete
  exact (by simpa using complete 2 (by simp))

structure FailureRecord where
  status : Nat
  fields : List Nat
  retained : Bool
deriving DecidableEq, Repr

structure RecordContract where
  allowedStatuses : List Nat
  requiredFields : List Nat
deriving DecidableEq, Repr

def Admissible (contract : RecordContract) (record : FailureRecord) : Prop :=
  record.status ∈ contract.allowedStatuses ∧
  ∀ field, field ∈ contract.requiredFields → field ∈ record.fields

theorem retained_does_not_entail_admissible :
    ∃ contract record,
      record.retained = true ∧ ¬ Admissible contract record := by
  exact ⟨⟨[7], [1, 2]⟩, ⟨7, [1], true⟩, rfl, by simp [Admissible]⟩

/-- If a run contains no failure records, a universal check over that list is
true without exercising any candidate failure shape. -/
theorem empty_failure_suite_is_vacuous (contract : RecordContract) :
    ∀ record ∈ ([] : List FailureRecord), Admissible contract record := by
  simp

def registeredContract : RecordContract := ⟨[7], [1, 2, 3]⟩

def directFailureSample : FailureRecord := ⟨7, [1, 2, 3, 4], true⟩

theorem direct_failure_sample_is_admissible :
    Admissible registeredContract directFailureSample := by
  simp [Admissible, registeredContract, directFailureSample]

#print axioms verified_complete_requires_availability
#print axioms declared_identifier_does_not_supply_payload
#print axioms retained_does_not_entail_admissible
#print axioms empty_failure_suite_is_vacuous
#print axioms direct_failure_sample_is_admissible

end Eosphorus.ArtifactAdmission

