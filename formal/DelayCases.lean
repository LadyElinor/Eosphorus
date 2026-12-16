import Delay

set_option autoImplicit false
namespace Eosphorus.Delay

private def paired : List Row :=
  [(1,0), (1,0), (1,0), (0,2), (1,2)] ++ List.replicate 11 (0,0)

example : paired.length = 16 := by decide
example : total Prod.fst paired = 4 ∧ total Prod.snd paired = 4 := by decide
example : misses Prod.fst paired = 4 ∧ misses Prod.snd paired = 2 := by decide
example : total Prod.fst [] = 0 ∧ misses Prod.snd [] = 0 := by decide
example : misses Prod.snd [(1,0)] < misses Prod.fst [(1,0)] := by decide
example : total Prod.snd [(1,0)] < total Prod.fst [(1,0)] := by decide
example : 2 * (3 + 1) < 4 * 3 := by decide
example : 2 * (2 + 2) = 4 * 2 := by decide
example : 2 * (1 + 3) > 4 * 1 := by decide

end Eosphorus.Delay
