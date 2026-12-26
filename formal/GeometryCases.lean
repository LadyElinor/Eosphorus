import Geometry
open Geometry

-- Negative controls alongside the general theorems.
example : ∃ a : Life, a.report = false ∧ a.pain = true :=
  ⟨⟨true,false,4⟩,rfl,rfl⟩
example : ∀ a : Life, a.report = a.pain → id a.report = a.pain :=
  fun _ h => h
example : ¬ speaks 2 3 ∧ speaks 5 4 := by unfold speaks; omega
example : ¬ free True 0 0 1 := IV1 _ _ _ (by decide)
example : ¬ joint 1 2 True True True 10 0 1 := V1 (by decide)
example : gain 4 3 4 10 2 7 ∧ ¬ gain 4 3 4 10 2 8 := by
  unfold gain speaks
  omega
example : fits (· = false) (fun _ => True) :=
  ⟨false,true,rfl,trivial,by decide⟩
example : owner 1 2 true false = 1 := rfl
example : leisure 12 5 3 2 2 ∧ ¬ leisure 12 5 3 2 3 := by
  unfold leisure
  omega
