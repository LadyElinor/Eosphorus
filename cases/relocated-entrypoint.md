# The tool that moved without changing

This is an invented package exercise prompted by a reproducible source-tree
failure. It does not describe a public service or a delivered effect.

A script begins at the package root. It imports `./tools/index.js`, reads
`./token.txt` and writes to `./outputs/`. A cleanup moves the script unchanged
to `scripts/legacy/` and gives it a new wrapper under `bin/`. The wrapper finds
the moved file. The moved file now looks for all three paths under
`scripts/legacy/`.

The bytes are the same. The program context is not.

## Change one fact at a time

1. Keep the content digest fixed and move only the consumer. Does the old
   relative reference still identify the same dependency?
2. Correct the import but leave the token and output paths relative to the new
   directory. Which advertised behavior remains untested?
3. Run unit tests that import only helper functions. What do they establish
   about the packaged command?
4. Add a source-tree smoke test. What would still be needed to warrant the
   installed package, a clean archive and a deployed service?
5. Replace every relative reference with an absolute path. Which portability,
   custody and disclosure problems appear?

The strongest objection is that relocation-sensitive code is ordinary and a
single source-tree failure may be cheap to repair. That is true. The lesson is
not to prohibit movement or require one path scheme. It is to bind a readiness
claim to the context actually tested and to retest the advertised entrypoint
after a location changes.
