import VerificationScope

namespace Eosphorus.VerificationScopeCases

open Eosphorus.VerificationScope

private def dependency : Receipt := ⟨7, 10, true, true⟩
private def listedOnly : Receipt := ⟨7, 20, true, false⟩
private def interrupted : Run := ⟨137, [dependency, listedOnly]⟩

example : Verifies dependency 7 10 := by decide
example : ¬ Verifies dependency 7 20 := by decide
example : ¬ Verifies dependency 6 10 := by decide
example : ¬ Verifies listedOnly 7 20 := by decide
example : HasVerified interrupted 7 10 := by
  exact ⟨dependency, by simp [interrupted], by decide⟩
example : ¬ HasVerified interrupted 7 20 := by
  simp [HasVerified, interrupted, dependency, listedOnly, Verifies]
example : BundleFaster ⟨1884, 620⟩ := by decide
example : ¬ BundleFaster ⟨818, 939⟩ := by decide

end Eosphorus.VerificationScopeCases
