import StudyRegistration

namespace Eosphorus.StudyRegistrationCases

open Eosphorus.StudyRegistration

def registrationReady : StudyReceipt :=
  ⟨true, false, false, false, 720, 720, 0, 0, false⟩

def externallyRegistered : StudyReceipt :=
  ⟨true, true, true, false, 720, 0, 0, 0, false⟩

def mixedExecutedMatrix : StudyReceipt :=
  ⟨true, true, true, true, 720, 719, 1, 719, false⟩

example : ¬ Registered registrationReady := by decide

example : Registered externallyRegistered := by decide

example : ¬ ExecutedRegisteredMatrix externallyRegistered := by decide

example : LedgerComplete registrationReady := by decide

example : ¬ ExecutedRegisteredMatrix registrationReady := by decide

example : ExecutedRegisteredMatrix mixedExecutedMatrix := by decide

example : ¬ ResultReady mixedExecutedMatrix := by decide

example : ResultReady { mixedExecutedMatrix with analysisFinalized := true } := by
  decide

end Eosphorus.StudyRegistrationCases
