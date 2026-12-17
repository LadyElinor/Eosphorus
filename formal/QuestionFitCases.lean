import QuestionFit

namespace Eosphorus.QuestionFitCases

open Eosphorus.QuestionFit

private def summaryTwo : Receipt := ⟨.summary, 2⟩
private def journalTwo : Receipt := ⟨.journal, 2⟩
private def asksSummary : Claim := ⟨.summary, 2⟩
private def asksJournal : Claim := ⟨.journal, 2⟩
private def asksProtocol : Claim := ⟨.protocol, 2⟩

example : summaryTwo.value = asksJournal.value := by decide
example : ¬ Supports summaryTwo asksJournal := by decide
example : Supports summaryTwo asksSummary := by decide
example : Supports journalTwo asksJournal := by decide
example : ¬ Supports journalTwo asksSummary := by decide
example : ¬ Supports summaryTwo asksProtocol := by decide
example : journalTwo.basis = asksJournal.basis :=
  support_requires_basis (receipt := journalTwo) (claim := asksJournal) (by decide)
example : ∃ receipt : Receipt, receipt.value = 2 ∧ ¬ Supports receipt asksJournal := by
  exact ⟨summaryTwo, rfl, by decide⟩

end Eosphorus.QuestionFitCases
