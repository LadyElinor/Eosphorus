import Std

namespace Eosphorus.RestrictionDuration

/-- Half-open exact integer intervals; the roster is already scoped. -/
def active (tick : Nat) (period : Nat × Nat) : Bool :=
  decide (period.1 ≤ tick ∧ tick < period.2)

def covered (tick : Nat) (periods : List (Nat × Nat)) : Bool :=
  periods.any (active tick)

/-- The supplied window must enumerate each eligible tick exactly once. -/
def burden (window : List Nat) (periods : List (Nat × Nat)) : Nat :=
  (window.filter (fun t => covered t periods)).length

theorem per_order_cap_not_cumulative :
    burden [0,1,2,3,4,5] [(0,3)] ≤ 3 ∧
    burden [0,1,2,3,4,5] [(3,6)] ≤ 3 ∧
    3 < burden [0,1,2,3,4,5] [(0,3),(3,6)] := by decide

theorem split_keeps_burden :
    burden [0,1,2,3,4,5] [(0,6)] =
    burden [0,1,2,3,4,5] [(0,2),(2,6)] := by decide

theorem overlap_count_once :
    burden [0,1,2,3,4,5] [(0,4),(2,6)] = 6 ∧
    burden [0,1,2,3,4,5] [(0,4)] +
      burden [0,1,2,3,4,5] [(2,6)] = 8 := by decide

theorem interrupted_burden :
    burden [0,1,2,3,4,5] [(0,2),(4,6)] = 4 := by decide

theorem clipping :
    burden [2,3,4,5] [(0,2),(2,4),(6,8),(5,9)] = 3 := by decide

theorem empty_window (periods : List (Nat × Nat)) :
    burden [] periods = 0 := rfl

#print axioms per_order_cap_not_cumulative
#print axioms split_keeps_burden
#print axioms overlap_count_once
#print axioms interrupted_burden
#print axioms clipping
#print axioms empty_window

end Eosphorus.RestrictionDuration
