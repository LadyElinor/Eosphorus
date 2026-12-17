import Witnesses

set_option autoImplicit false
namespace Eosphorus.Witnesses

-- Origin 1 supplies the officeholder's name to both role accounts.
example : pair [[2,1]] [[3,1]] = false := by decide
example : pair [[2,1],[4]] [[3,1]] = true := by decide
example : pooled [[2,1],[4]] [[3,1]] = false := by decide
example : pair [[4]] [[5]] = true := by decide
example : pair [] [[5]] = false := by decide
example : pooled [] [[5]] = true := by decide
-- Empty origin lists would pass vacuously. Exclude them at intake.
example : pair [[]] [[]] = true := by decide
-- Every single removal leaves a route, yet every two routes overlap.
private def triangle : List Route := [[1,2],[2,3],[1,3]]
example : [1,2,3].all (fun x => triangle.any fun a => !(a.contains x)) = true := by decide
example : pair triangle triangle = false := by decide

end Eosphorus.Witnesses
