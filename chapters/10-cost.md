[Contents](../README.md)　 /　 [Detailed contents](../CONTENTS.md)

# 10　Query cost and pruning

## Block pruning

A warehouse stores four days in four blocks of equal size. The report asks for day two. If each block contains every day, how many blocks can a min/max date index exclude?

![Days 1–4 → Filter day 2 → Mixed 4, Sorted 1](../figures/10-cost.svg)

A block can be skipped when its entire range lies outside the predicate. A range containing day two is only a candidate. It might contain day one and day four with nothing in between.

## Estimating candidate bytes

```sql
WITH blocks(layout, lo, hi, mb) AS (
 VALUES ('mixed',1,4,10),('mixed',1,4,10),('mixed',1,4,10),('mixed',1,4,10),
        ('sorted',1,1,10),('sorted',2,2,10),('sorted',3,3,10),('sorted',4,4,10)
)
SELECT layout, SUM(mb) FROM blocks WHERE 2 BETWEEN lo AND hi
GROUP BY layout ORDER BY layout;
```

**Result**　40 MB mixed, 10 MB sorted

## Recap

This models metadata pruning. It does not measure a cloud bill. Reordering data has a cost too. Compare the savings over repeated queries with the work needed to maintain the layout.

## Exercise

Maintenance costs the equivalent of 120 MB scanned. When is the first net saving?

---

[Check your answer](../ANSWERS.md#answer-10)　 ·　 [Next → Document layout and OCR](11-layout.md)
