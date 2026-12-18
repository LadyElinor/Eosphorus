import SettlementReporting
namespace Eosphorus.SettlementReporting
example : (unchecked (unchecked ⟨false, 0⟩)).count = 2 := by decide
example : (once (once ⟨false, 0⟩)).count = 1 := by decide
example : (once ⟨true, 6⟩).count = 6 := by decide
example : canComplete (markComplete late) = false := by decide
example : canRefund (refund late) = false := by decide
end Eosphorus.SettlementReporting
