[Book](../README.md) · [Contents](../CONTENTS.md) · [Offline edition](../README.md#take-the-picture-test-offline)

# 14　Precision and recall

## Four alerts before lunch

A reviewer can check four suspected document matches before lunch. A detector ranks six candidates. The team chooses a cutoff of 80. Cover the Verified row and choose the alerts the reviewer will see.

![Scores A to F are 95, 93, 88, 86, 72 and 61. Only C is a false match.](../figures/14-evaluation-1.svg)

Now uncover the Verified row. A second reviewer checked every candidate, including the two below the cutoff. That extra work lets you answer a question the morning queue alone can’t answer.

## What did the reviewer receive?

The queue contains A, B, C and D. Three are real matches. One is a false alarm. If you want to know how much of the reviewer’s time went toward real matches, divide three by four. That fraction is **precision**.

![A B C D were flagged. A B D E F are valid.](../figures/14-evaluation-2.svg)

## What did the detector miss?

Start again with all five true matches. The detector found A, B and D. It missed E and F. Three out of five gives **recall**, or 60%. Without the independent review of the rejected candidates, you wouldn’t know about E and F.

A manager suggests raising the cutoff to 90 to eliminate false alarms. Follow D as you move the cutoff. Does removing C cost you anything else?

![Raising the cutoff from 80 to 90 removes C and D.](../figures/14-evaluation-3.svg)

The line marks the cutoff. Watch D move out of the queue.

![At 80 the alerts are A, B, C, D. At 90 only A and B survive. C is a false alarm, D is a correct match.](../figures/14-evaluation-trace.svg)

At 90, every alert is correct. Recall falls to two out of five. If missing D is expensive, a clean queue may be a poor trade.

## Counting the outcomes

```sql
WITH predictions(score, truth) AS (
  VALUES (95,1),(93,1),(88,0),(86,1),(72,1),(61,1)
)
SELECT SUM(score>=80 AND truth=1), SUM(score>=80 AND truth=0),
       SUM(score<80 AND truth=1) FROM predictions;
```

At 80 the three numbers are correct alerts, false alarms and missed matches, in that order. The query returns 3, 1 and 2. Each row stands for one candidate with an independent judgment. If two alerts can claim the same document, settle the matching rule before computing either score.

## Exercise

Lower the cutoff to 70. Which ID enters the queue? Recalculate both scores. Can the morning reviewer still finish the queue?

---

[← Previous chapter](13-inventory.md) · [Check your answer](../ANSWERS.md#answer-14)　 ·　 [Next → Reviewing a coding agent’s changes](15-permissions.md)
