import Method

set_option autoImplicit false
namespace Eosphorus.Method

example : ¬ agree ⟨1, 1, 30, 0⟩ := by unfold agree count; decide
example : agree ⟨1, 1, 0, 0⟩ := by unfold agree count; decide
example : agree ⟨1, 1, 30, 15⟩ := by unfold agree count; decide
example : ¬ agree ⟨1, 1, 30, 9⟩ := by unfold agree count; decide
example : agree ⟨1, 0, 30, 0⟩ := by unfold agree count; decide

example : path 1 2 3 4 5 6 := by unfold path; decide
example : path 1 2 4 3 5 6 := by unfold path; decide
example : path 1 2 0 0 5 6 := by unfold path; decide
example : ¬ path 1 2 3 3 4 5 := by unfold path; decide
example : path 3 4 5 6 7 8 := by unfold path; decide

end Eosphorus.Method
