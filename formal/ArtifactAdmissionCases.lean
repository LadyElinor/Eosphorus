import ArtifactAdmission

namespace Eosphorus.ArtifactAdmissionCases

open Eosphorus.ArtifactAdmission

def incomplete : ManifestState := ⟨[1, 2], [1], [1]⟩

example : ¬ AvailableComplete incomplete := by
  intro complete
  have available := complete 2 (by simp [incomplete])
  simpa [incomplete] using available

example : VerificationSound incomplete := by
  simp [VerificationSound, incomplete]

example : ¬ VerifiedComplete incomplete := by
  intro complete
  have verified := complete 2 (by simp [incomplete])
  simpa [incomplete] using verified

example : Admissible registeredContract directFailureSample :=
  direct_failure_sample_is_admissible

example : ¬ Admissible ⟨[7], [1, 2, 3]⟩ ⟨7, [1, 2], true⟩ := by
  simp [Admissible]

example : (∀ record ∈ ([] : List FailureRecord),
    Admissible registeredContract record) := by simp

end Eosphorus.ArtifactAdmissionCases

