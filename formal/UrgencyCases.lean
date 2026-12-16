import Urgency

set_option autoImplicit false
namespace Eosphorus.Urgency

private def east : Request := ⟨12, 15⟩
private def west : Request := ⟨12, 20⟩
private def held : Request := ⟨12, 24⟩

example : alone east ∧ alone west := by
  unfold alone east west
  decide

example : ¬ feasible east west := by
  rw [exact_test east west (by decide)]
  unfold alone east west
  decide

example : ¬ feasible east ⟨12, 23⟩ := by
  rw [exact_test east ⟨12, 23⟩ (by decide)]
  unfold alone east
  decide

example : feasible east held := by
  rw [exact_test east held (by decide)]
  unfold alone east held
  decide

example : ¬ schedule east held 12 0 := by
  unfold schedule east held
  decide

example : ¬ feasible ⟨16, 15⟩ held := first_miss _ _ (by decide)

example : feasible ⟨10, 15⟩ ⟨10, 20⟩ := by
  rw [exact_test _ _ (by decide)]
  unfold alone
  decide

end Eosphorus.Urgency
