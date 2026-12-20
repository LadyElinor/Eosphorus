import Std

namespace Eosphorus.OptionMenu

inductive Status where
  | necessary | possible | excluded | inconsistent
deriving DecidableEq, Repr

/-- A supplied possible menu at one fixed occasion. -/
def compatible (observed : Nat) (menus : List (List Nat)) :=
  menus.filter (fun menu => menu.contains observed)

def assess (observed alternative : Nat) (menus : List (List Nat)) : Status :=
  let ms := compatible observed menus
  if ms.isEmpty then .inconsistent
  else if ms.all (fun m => m.contains alternative) then .necessary
  else if ms.any (fun m => m.contains alternative) then .possible
  else .excluded

theorem no_menus (observed alternative : Nat) :
    assess observed alternative [] = .inconsistent := rfl

theorem no_compatible_menu :
    assess 0 1 [[], [1]] = .inconsistent := by decide

theorem same_observed_different_options :
    assess 0 1 [[0]] = .excluded ∧
    assess 0 1 [[0, 1]] = .necessary := by decide

theorem mixed_options :
    assess 0 1 [[0], [0, 1]] = .possible := by decide

theorem outside_menu_does_not_supply_option :
    assess 0 1 [[1], [0]] = .excluded := by decide

theorem observed_is_present :
    assess 0 0 [[], [1], [0], [0, 1]] = .necessary := by decide

/-- The observed outcome alone cannot classify the alternative. -/
theorem observation_not_classifier (f : Nat → Status)
    (h₁ : f 0 = assess 0 1 [[0]])
    (h₂ : f 0 = assess 0 1 [[0, 1]]) : False := by
  have h : Status.excluded = Status.necessary := h₁.symm.trans h₂
  cases h

#print axioms no_menus
#print axioms no_compatible_menu
#print axioms same_observed_different_options
#print axioms mixed_options
#print axioms outside_menu_does_not_supply_option
#print axioms observed_is_present
#print axioms observation_not_classifier
end Eosphorus.OptionMenu
