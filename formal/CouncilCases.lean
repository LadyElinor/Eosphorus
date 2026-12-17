import Council

namespace Eosphorus.CouncilCases

open Eosphorus.Council

private def clear : Readout := ⟨9, true, false, true⟩
private def objected : Readout := ⟨9, true, true, true⟩
private def unchecked : Readout := ⟨9, false, false, true⟩
private def unauthorized : Readout := ⟨9, true, false, false⟩

example : Ready clear := by decide
example : ¬ Ready objected := by decide
example : ¬ Ready unchecked := by decide
example : ¬ Ready unauthorized := by decide
example : clear.score = objected.score := by decide
example : clear.unansweredObjection ≠ objected.unansweredObjection := by decide
example : (reviseObjection objected false).score = objected.score := by
  exact objection_revision_preserves_score _ _
example : ∃ readout : Readout, readout.score = 11 ∧ ¬ Ready readout := by
  exact score_alone_is_insufficient 11

private def mixed : SignalReceipt := ⟨1, some 10, [10, 20], none⟩
private def surveillance : SignalReceipt := ⟨2, some 20, [20], none⟩
private def unknownA : SignalReceipt := ⟨3, none, [], some 30⟩
private def unknownB : SignalReceipt := ⟨4, none, [], some 30⟩

example : apparentKey mixed ≠ apparentKey surveillance := by decide
example : SharesFamily mixed surveillance := by
  exact ⟨20, by simp [mixed], by simp [surveillance]⟩
example : apparentKey unknownA ≠ apparentKey unknownB := by decide
example : ¬ SharesFamily unknownA unknownB := by
  simp [SharesFamily, unknownA, unknownB]
example : SharesAuditedOrigin unknownA unknownB := by
  exact ⟨30, rfl, rfl⟩

end Eosphorus.CouncilCases
