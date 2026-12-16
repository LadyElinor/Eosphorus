# Eosphorus

**The Great Work · Book I**  
*What may we ask of one another?*

A town has two appointments and two people who need them. One needs the early hour, the other the late one. The town has enough time to serve both. It can also, with perfect sincerity, make two promises it cannot keep.

The trouble begins when the town has to put a name against each hour before it knows who can come when.

[Read the argument](cases/hearing.md#the-promise-made-twice) · [Begin with the book](book/01-attention.md) · [Examine the proofs](formal/README.md)

## Preamble

We begin with the fact that there is something it is like to be here. I know this of my own life from within. Much of yours reaches me through what you choose to share, what we do together and what I am able to notice. I can be wrong about you. I can also be given power to make my mistake consequential for you.

That is where the study of attention meets the study of government.

We undertake to tell the truth as far as we can establish it, to honor lives in their own right, to protect the freedom to shape a life and to make power answerable to those who live with its consequences. We offer reasons for these commitments. We expect disagreement about their foundations and about what they ask of us when they conflict.

We hope for a commonwealth in which the person with the least power can refuse without losing the necessities of life, correct an account before it closes a door, and have time to spend in ways no institution needs to justify. Some of the goods we most desire depend on an invitation that another person remains free to decline.

Our work includes learning where our own inquiry should end.

## The first book

| Reading | The question it takes up |
| --- | --- |
| I · [The room before the question](book/01-attention.md) | What does attention disclose? Where do our moral commitments enter the argument? |
| II · [What may we say of one another?](book/02-relationships.md) | What warrants belief in a relationship, a claim upon a person or the exercise of power? |
| III · [The terms of public power](book/03-government.md) | Who wrote the terms, who supplies the time and who can still change the outcome? |
| IV · [Proverbs for the council table](book/04-proverbs.md) | Which saying would change our next question? When would it mislead us? |
| Case I · [A vote in private](cases/ballot.md) | What does a public count leave out? What should an audit leave private? |
| Case II · [A hearing before the list closes](cases/hearing.md) | When can a better offer spare a private question? What if another person needs the same hour? |
| [Formal arguments](formal/README.md) | What follows from the assumptions? Which assumptions could a reader overturn? |
| [Sources and limits](SOURCES.md) | Which prior results carry over, what is new here and what remains open? |

## A rule for reading the work

> A sentence travels faster after it loses its conditions.

A public record can establish that a rule was issued. A participant can describe what changed for them. A proof can establish what follows given specified premises. A proposed article can express what we think a public office ought to do. Each deserves a hearing on its own terms.

Here is our first example. If a person can decline a question in every situation we are considering, and declining gives the office no new option, any plan guaranteed to work must already have a response that works without an answer. Take the action it would choose after silence.

This small result leaves several questions unsettled. Asking may still help. The person may want to be asked. An office might be able to create a new option by spending money or changing a rule. And the resulting offer may use an hour already promised to somebody else. These are reasons to examine the design of the institution as closely as the information it collects.

## At the workbench

The fictional hearing uses Python 3.11 or later and its standard library. The proofs use Lean 4.19.0 and its standard library. Each can be run separately from this directory.

```sh
python3 inquiry.py
python3 -m unittest discover -s tests -v
lean -DwarningAsError=true formal/Eosphorus.lean
```

The [tests](tests/test_inquiry.py) check source withdrawal, conflicting reports, time, privacy and competing promises. They compare a finite search with direct enumeration across 2,304 small inquiry tables. The [Lean file](formal/Eosphorus.lean) contains 19 results, including counterexamples. The [checks](https://github.com/LadyElinor/Eosphorus/actions/workflows/check.yml) run on pushes and pull requests. Neither program takes decisions about people.

## How to disagree with us

Start with one sentence. Name the source, counterexample, omitted person or rival commitment that could change it. Show what a decision maker would do differently and who would bear the difference. Keep personal details out of public submissions. A fictional example is enough to demonstrate a logical error.

The [review sheet](REVIEW.md) is for readers working alone or in company. Our first unresolved challenge is to give an independent reader an unfamiliar decision and ask whether our method helps someone get a consequential mistake corrected before the last useful hour.

*First working edition · 16 December 2026*
