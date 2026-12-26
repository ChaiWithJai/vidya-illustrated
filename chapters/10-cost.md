[Book](../README.md) · [Contents](../CONTENTS.md) · [Offline edition](../README.md#take-the-picture-test-offline)

# 10　Query cost and pruning

## Four blocks for a one-day report

A daily report returns one day of orders. The warehouse reads 40 MB to produce it. You have four blocks of 10 MB each. The only facts available before opening a block are its earliest and latest day.

You want day 2. Which blocks can you leave closed?

![All four blocks contain days 1 through 4.](../figures/10-cost-1.svg)

## What the range can rule out

Every block above starts at 1 and ends at 4. Any of them could contain day 2. The warehouse has to open all four. Put the same rows in date order and try again.

![Four separate days, only block 2 can match day 2.](../figures/10-cost-2.svg)

Three blocks now lie entirely outside the requested day. The warehouse can skip 30 MB. Skipping a block before reading its rows is called **pruning**.

## A block with a hole

A candidate block can still produce no matches. Hide everything except the two range labels on the left. Which of these blocks contains day 2?

![Two blocks share bounds 1–4. Only A holds day 2.](../figures/10-cost-3.svg)

The labels alone can’t tell you. After opening both blocks the row filter rejects every row in B. A report showing zero matching rows can still cost something to run.

## Estimating bytes read

```sql
WITH blocks(layout, lo, hi, mb) AS (
 VALUES ('mixed',1,4,10),('mixed',1,4,10),('mixed',1,4,10),('mixed',1,4,10),
        ('sorted',1,1,10),('sorted',2,2,10),('sorted',3,3,10),('sorted',4,4,10)
)
SELECT layout, SUM(mb) FROM blocks WHERE 2 BETWEEN lo AND hi
GROUP BY layout ORDER BY layout;
```

The query sums the sizes of candidate blocks. It predicts 40 MB for mixed data and 10 MB for sorted data. It models range pruning only. A real query profile can include column selection, caching and other effects.

Reordering the table also takes work. If you run this report only once, spending the equivalent of a 120 MB read to save 30 MB would leave you behind.

## Exercise

Maintenance costs the equivalent of 120 MB scanned. When is the first net saving?

---

[← Previous chapter](09-partitions.md) · [Check your answer](../ANSWERS.md#answer-10)　 ·　 [Next → Document layout and OCR](11-layout.md)
