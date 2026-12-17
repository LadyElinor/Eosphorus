# The value that stayed in the shell

This is a fictional counterexample.

A deployment job checks a remote branch. Inside the shell it sets:

- `reported = completed`
- `verified = not-on-remote`

The receipt writer is a child process. The variables were not exported, so it
reads its defaults:

- `reported = completed`
- `verified = unknown`

It writes a valid JSON receipt and flushes it to disk. A later checker confirms
the receipt's schema and digest.

The receipt is authentic as a record of what the child received. It is not a
record of what the remote check observed. The verification was performed but
not spent into the artifact on which the next decision relies.

Questions:

1. Which boundary lost the decisive value?
2. Would signing the receipt repair the missing observation?
3. What test would fail if the receipt writer used defaults?
4. Which downstream decisions must be reopened?
5. What is the smallest binding that would make the result replayable?

