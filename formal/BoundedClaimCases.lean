import BoundedClaim

namespace Eosphorus.BoundedClaimCases

open Eosphorus.BoundedClaim

private def full : IntervalCertificate :=
  ⟨9, 256, 1024, true, true, true⟩

private def endpointsOnly : IntervalCertificate :=
  ⟨9, 256, 1024, false, true, true⟩

private def unplayed : IntervalCertificate :=
  ⟨9, 256, 1024, true, false, true⟩

example : WarrantsInterval full 9 256 1024 := by decide
example : WarrantsInterval full 9 400 800 := by decide
example : ¬ WarrantsInterval full 9 200 800 := by decide
example : ¬ WarrantsInterval full 9 800 400 := by decide
example : ¬ WarrantsInterval full 8 400 800 := by decide
example : ¬ WarrantsInterval endpointsOnly 9 256 1024 := by decide
example : ¬ WarrantsInterval unplayed 9 256 1024 := by decide
example : Supports full 9 (.bounded 400 800) := by decide
example : ¬ Supports full 9 .recurring := by decide
example : PrefixAgree 50 alwaysPass (finiteOnly 50) :=
  (same_prefix_opposite_recurrence 50).1
example : Recurs alwaysPass :=
  (same_prefix_opposite_recurrence 50).2.1
example : ¬ Recurs (finiteOnly 50) :=
  (same_prefix_opposite_recurrence 50).2.2
example : EndpointsAgree alwaysPass hiddenMiddle ∧
    ThreePass alwaysPass ∧ ¬ ThreePass hiddenMiddle :=
  same_endpoints_opposite_middle

end Eosphorus.BoundedClaimCases
