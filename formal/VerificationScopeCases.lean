import VerificationScope

namespace Eosphorus.VerificationScopeCases

open Eosphorus.VerificationScope

private def dependency : Receipt := ⟨7, 10, 30, 40, true, true⟩
private def listedOnly : Receipt := ⟨7, 20, 30, 50, true, false⟩
private def interrupted : Run := ⟨137, [dependency, listedOnly]⟩

example : Verifies dependency 7 10 30 40 := by decide
example : ¬ Verifies dependency 7 20 30 40 := by decide
example : ¬ Verifies dependency 6 10 30 40 := by decide
example : ¬ Verifies dependency 7 10 30 50 := by decide
example : ¬ Verifies listedOnly 7 20 30 50 := by decide
example : HasVerified interrupted 7 10 30 40 := by
  exact ⟨dependency, by simp [interrupted], by decide⟩
example : ¬ HasVerified interrupted 7 20 30 50 := by
  simp [HasVerified, interrupted, dependency, listedOnly, Verifies]
example : WarrantedStudy ⟨7, 620, 99, true, true, true, true⟩ 7 620 99 := by decide
example : ¬ WarrantedStudy ⟨7, 620, 99, true, false, true, true⟩ 7 620 99 := by decide
example : ¬ WarrantedStudy ⟨7, 620, 99, true, true, false, true⟩ 7 620 99 := by decide
example : BundleFaster ⟨1884, 620⟩ := by decide
example : ¬ BundleFaster ⟨818, 939⟩ := by decide

end Eosphorus.VerificationScopeCases
