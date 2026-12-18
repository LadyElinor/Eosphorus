import AuthorityHistory

namespace Eosphorus.AuthorityHistoryCases
open Eosphorus.AuthorityHistory

private def old : Grant := ⟨1, 7, 0, some 60, none⟩
private def replacement : Grant := ⟨2, 7, 120, none, none⟩

example : activeAt old 7 30 = true := by decide
example : activeAt replacement 7 30 = false := by decide
example : candidates [replacement, old] 7 30 = [old] := by decide
example : candidates [replacement, old] 7 60 = [] := by decide
example : candidates [replacement, old] 7 120 = [replacement] := by decide

end Eosphorus.AuthorityHistoryCases
