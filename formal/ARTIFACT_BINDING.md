# The label is not the artifact

[Case](../cases/labeled-crate.md) · [Five results](ArtifactBinding.lean) · [Seven examples](ArtifactBindingCases.lean)

`PresenceCheckPassed` records only that the named object exists and is
nonempty. `ArtifactIdentityBound` additionally requires nonblank, matching
payload digest, format and source revision fields. The counterexamples show
that presence can coexist with a stale payload and revision, and that a
matching digest does not establish a claimed format. Equal blank fields do not
silently qualify as bindings. A fully matching supplied record passes the
narrow positive example.

All observations are premises. The model does not hash a file, parse STEP,
authenticate Git, verify CAD geometry, validate an interface or establish
mechanical safety. A format parser could be wrong, a source revision could be
untrusted, and a perfectly bound artifact could still be a placeholder. Those
remain separate warrants.
