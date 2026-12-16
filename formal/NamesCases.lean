import Names

set_option autoImplicit false
namespace Eosphorus.Names

private def original (m : Bool × Bool) := m.1
private def swapped (m : Bool × Bool) := !m.1
private def merged (_ : Bool × Bool) := false

example : SameGroups original swapped := by
  apply relabel original Bool.not
  intro x y
  cases x <;> cases y <;> decide

example (m : Bool × Bool) : original m ≠ swapped m := by
  obtain ⟨x, y⟩ := m
  cases x <;> cases y <;> decide

example : ¬ SameGroups original merged := by
  intro h
  have bad := (h (true, false) (false, true)).mpr rfl
  cases bad

-- One checked occurrence per group does not prevent a split.
private def splitName (m : Bool × Bool) := m.1 != m.2
example (x : Bool) : original (x, false) = splitName (x, false) := by
  cases x <;> decide
example : original (true, true) ≠ splitName (true, true) := by decide

end Eosphorus.Names
