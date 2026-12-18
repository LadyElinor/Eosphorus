# The crate with the newer label

A workshop retains a nonempty export named for a newer interchange format. A
handoff receipt lists a digest, a revision and the total byte count. The
checker confirms that the file exists. It also confirms that the parameter
file is current, but it never recomputes the export digest or reads the
format declaration inside the export.

After the design changes, the old export and old receipt remain together. The
presence check still passes. An independent parser reports the older format,
and a fresh digest differs from the declared one. The filename, the existence
of bytes and the workshop's intention are all true; the claimed artifact
identity is not established.

The correction is not to discard the artifact or accuse the workshop of
fabrication. Preserve the receipt, the current observation and the mismatch.
Regenerate or explicitly retire the handoff, and require a checker to compare:

1. the declared digest with the retained bytes;
2. the declared format with an independently parsed format;
3. the declared revision with the source revision that produced the bytes;
4. the declared member count and size with the retained bundle.

A generated continuous-integration receipt may answer the current-build
question even when a committed handoff does not. Keep those two receipts
separate.

> A filename is a promise, not a witness.

[The formal boundary](../formal/ARTIFACT_BINDING.md) · [The source audit](../integration/notes/ROVER-001.md)
