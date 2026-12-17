import AttestedState

open AttestedState

def baseBinding : Binding := ⟨1, 1, 7, 9, 3, 4⟩
def nextBinding : Binding := ⟨1, 2, 7, 9, 3, 4⟩
def doneHere : Claim := ⟨Status.done, baseBinding⟩
def doneThere : Claim := ⟨Status.done, nextBinding⟩

example : Warrants { observed := doneHere, exported := true } doneHere := by
  exact exact_exported_warrants doneHere

example : ¬ Warrants { observed := doneHere, exported := false } doneHere := by
  exact unexported_does_not_warrant doneHere

example : doneHere.status = doneThere.status := by
  rfl

example : doneHere.binding ≠ doneThere.binding := by
  decide

example : ¬ Warrants { observed := doneHere, exported := true } doneThere := by
  apply binding_mismatch_blocks
  decide

