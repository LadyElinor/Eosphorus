# The question travels with the answer

`QuestionFit.lean` distinguishes three supplied bases: what a summary said, what a journal records and what a protocol requires. A receipt supports the deliberately small claim only when both its basis and value match.

The five named results establish that support entails each match, that an exact receipt supports its claim, that equal values can still fail support and that changing the requested basis invalidates an earlier match. `QuestionFitCases.lean` checks eight concrete examples, including a summary and a journal that both say two.

From `formal/`, run:

```sh
lean -DwarningAsError=true QuestionFit.lean
lean -DwarningAsError=true QuestionFitCases.lean
```

This is a type boundary, not a language model. It assumes the basis labels and values. It cannot determine what a question means, whether the record is authentic or complete, whether the value is true, or whether an answer is useful. A mistaken label can make a formally matching receipt irrelevant in ordinary language. The independently worded Babalon challenge in `integration/check_question_fit.py` demonstrates that upstream problem rather than solving it.
