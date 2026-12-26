[Contents](../README.md)　 /　 [Detailed contents](../CONTENTS.md)

# 14　Precision and recall

## Confusion matrices

A detector reports four matches. Three are correct. A reviewer finds two more that the detector missed. Is the score three out of four or three out of five?

![4 predicted → 3 correct, 1 false alarm → 5 actual](../figures/14-evaluation.svg)

Precision asks how much of the predicted set is correct. Recall asks how much of the reference set was recovered. Draw the three correct items in both sets. Use the same matching rule throughout.

## Trading recall for precision

```sql
WITH predictions(score, truth) AS (
  VALUES (95,1),(93,1),(88,0),(86,1),(72,1),(61,1)
)
SELECT SUM(score>=80 AND truth=1), SUM(score>=80 AND truth=0),
       SUM(score<80 AND truth=1) FROM predictions;
```

**Result**　3 true positives, 1 false positive, 2 false negatives

## Recap

At 80 the precision is 75% and recall is 60%. At 90 both remaining predictions are correct, but only two of five real instances survive. At zero predictions, precision has a zero denominator. Show the counts alongside the convention you choose.

## Exercise

What changes at 70?

---

[Check your answer](../ANSWERS.md#answer-14)　 ·　 [Next → Agent permissions](15-permissions.md)
