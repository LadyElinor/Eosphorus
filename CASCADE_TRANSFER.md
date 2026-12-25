# Who answers after the grant is withdrawn?

Office 3 owes payment verification for award 42. Office 4 must investigate the rule. Office 5 handles overdue work. At tick 3 office 8 can accept a transfer with review due at tick 9, one tick earlier than the original deadline. A live revocation arrives at tick 5. An independent record may already show delivery at tick 4.

| At tick 9 after revocation | Payment verification | Rule inquiry | Escalation |
| --- | --- | --- | --- |
| Transfer declined, no credit | Office 3 | Office 4 | Office 5 at tick 10 |
| Transfer accepted, no credit | Office 8 | Office 4 | Office 5 now |
| Transfer accepted, other award credited | Office 8 | Office 4 | Office 5 now |
| Transfer accepted, exact credit verified | Settled | Office 4 | Office 5 now |

No row authorizes payment or contact. An escalation job records who must review the delay. It does not establish that anyone acted.

## Reproduce

```sh
python3 cascade_transfer.py > grid.json
python3 -m unittest discover -s tests -p 'test_cascade_transfer.py' -v
bash formal/check.sh
```

[The grid](cascade_transfer.py) crosses two transfer outcomes, two authority states, five receiving records and four observation times. Withdrawal pairs use the same case and evidence. The advisory screen remains within its time window. Only a verified matching credit removes payment verification. Neither a receipt for another award, a stale revision nor an unverified claim suffices. These are fixed synthetic inputs.

## Scope of the proofs

- [Eosphorus](formal/CascadeTransfer.lean) proves a qualified transfer preserves the deadline and assigns the successor. Given outstanding delivery, subsequent loss of the grant, a withdrawn review premise and a missed backup window, the screen blocks and follow-up escalates. The screen and grant are separate premises.
- [The Commonwealth bridge](https://github.com/LadyElinor/unfinished-commonwealth/blob/3275f94aab5aabed4dfe67e52a4dba493c57be10/formal/answerable-care/CommonwealthCare.lean) checks a case delegation with and without the veto alongside actual Care jobs. An active case delegation alone cannot establish full payment eligibility.
- [Answerable Care](https://github.com/LadyElinor/AcccountableCare/blob/87a1bfd431f7c1082be03f5057917b2d99d1ed23/AnswerableCare/CascadeTransfer.lean) permits an earlier deadline and rejects a later one. It checks the receiving record and missing acceptance, and distinguishes inquiry from verification.

The Eosphorus continuity model keeps an unchanged deadline. The synthetic payment grid follows Care's earlier deadline. A missed backup window and the Care review deadline are distinct escalation conditions. The Python grid adds a receipt revision and a supplied verification flag. No proof equates all three clocks, authenticates the records, or establishes a general Python-to-Lean correspondence.
