import Refusal
set_option autoImplicit false
namespace Eosphorus.RefusalCases
open Eosphorus.Refusal

private def ruth : Request := ⟨7,4⟩
private def cutBoth : Policy := {intact with award := fun _ => 2}
private def extra : Policy := {intact with deliver := fun _ yes n => if yes then n+1 else n}

example : Protected intact ruth := fun _ => Nat.le_refl _
example : offer downgrade ruth true = 4 ∧ offer downgrade ruth false = 0 := by decide
example : downgrade.award = intact.award := rfl
example : ¬ Protected downgrade ruth := fun h => (by decide : ¬ 4 ≤ 0) (h false)
example : offer cancel ruth false = offer cancel ruth true := by decide
example : received cancel ruth false = 0 ∧ received cancel ruth true = 4 := by decide
example : ¬ Protected cancel ruth := fun h => (by decide : ¬ 4 ≤ 0) (h false)
example : received cutBoth ruth true = received cutBoth ruth false := by decide
example : ¬ Protected cutBoth ruth := fun h => (by decide : ¬ 4 ≤ 2) (h true)
example : Protected extra ruth := by intro yes; cases yes <;> decide
example : received extra ruth true ≠ received extra ruth false := by decide
example : Protected cancel ⟨7,0⟩ := fun _ => Nat.zero_le _
end Eosphorus.RefusalCases
