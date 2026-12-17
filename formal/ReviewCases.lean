import Review

open Eosphorus.Review

example : Agree (fun _ : Bool => false) (fun _ => false) := by
  intro item
  rfl

example : owner ⟨0, by decide⟩ = .frequent := by decide
example : owner ⟨2, by decide⟩ = .frequent := by decide
example : owner ⟨3, by decide⟩ = .single := by decide
example : correct ⟨2, by decide⟩ = true := by decide
example : correct ⟨3, by decide⟩ = false := by decide
example : Covered .frequent = true := by decide
example : Covered .single = false := by decide

def mixedEvidence : Evidence := ⟨true, true, true, false⟩

example : openRead mixedEvidence = .conflict := by decide
example : specificRead mixedEvidence = .positive := by decide
example : correctCount [true, true, true, false] = 3 := by decide
example : correctCount [true, true, true] = 3 := by decide
example : [true, true, true].length < [true, true, true, false].length := by decide
