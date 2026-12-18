import ScoreBoundary

namespace Eosphorus.ScoreBoundary

example : first true > first false := by decide
example : second true > second false := by decide
example : 80 ≤ first true := by decide
example : ¬ (80 ≤ second true) := by decide
example : SameThreshold first second 0 := by
  intro a
  cases a <;> decide
example : first true ≠ second true := by decide
example : ¬ SameOrder (fun _ : Bool => (0 : Int)) (fun a => if a then 1 else 0) := by
  intro ordered
  have impossible := (ordered true false).mp (by decide)
  exact (by decide : ¬ ((1 : Int) ≤ 0)) impossible

example : Contained (fun _ : Bool => False) (fun _ => False) := by
  intro a impossible
  exact False.elim impossible

example : Contained (fun a : Bool => a = true) (fun _ => True) := by
  intro a h
  trivial

end Eosphorus.ScoreBoundary
