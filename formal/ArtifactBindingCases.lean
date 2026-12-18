import ArtifactBinding

namespace Eosphorus.ArtifactBindingCases

open Eosphorus.ArtifactBinding

def stale : ArtifactReceipt :=
  ⟨true, 148996, "old", "new", "AP242", "AP214", "r1", "r2"⟩

example : PresenceCheckPassed stale := by decide
example : ¬ DigestBound stale := by decide
example : ¬ FormatBound stale := by decide
example : ¬ RevisionBound stale := by decide
example : ¬ ArtifactIdentityBound stale := by decide

def current : ArtifactReceipt :=
  ⟨true, 148996, "new", "new", "AP242", "AP242", "r2", "r2"⟩

example : ArtifactIdentityBound current := by decide
example : FormatBound current := identity_binding_requires_format (by decide)

end Eosphorus.ArtifactBindingCases
