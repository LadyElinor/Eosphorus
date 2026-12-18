import BudgetContinuity

set_option autoImplicit false
namespace Eosphorus.BudgetContinuityCases
open Eosphorus.BudgetContinuity

def one : Grant := ⟨7, 10, 5, 1⟩

example : liveAt one 9 = false := by decide
example : liveAt one 10 = true := by decide
example : liveAt one 15 = true := by decide
example : liveAt one 16 = false := by decide
example : admits one 0 1 11 = true := by decide
example : admits one 1 1 12 = false := by decide
example : admits one 0 2 11 = false := by decide
example : liveAt {one with issued := 1_000} 1_000 = true := by decide

end Eosphorus.BudgetContinuityCases
