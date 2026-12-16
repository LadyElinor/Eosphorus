import Horizon

set_option autoImplicit false
namespace Eosphorus.Horizon

example : classify 2 6 none = .undecided := by decide
example : classify 6 6 none = .missed := by decide
example : classify 6 6 (some 6) = .timely := by decide
example : classify 8 6 (some 7) = .missed := by decide
example : classify 2 6 (some 1) = .timely := by decide

private def a : List Status := [.timely, .missed]
private def b : List Status := [.undecided, .undecided]

example : tally .missed b < tally .missed a := by decide
example : tally .timely b < tally .timely a := by decide
example : Extends b a := .cons (.inl rfl) (.cons (.inl rfl) .nil)
example : Extends b [.missed, .missed] := .cons (.inl rfl) (.cons (.inl rfl) .nil)
example : Extends b [.timely, .timely] := .cons (.inl rfl) (.cons (.inl rfl) .nil)

end Eosphorus.Horizon
