[Contents](../README.md)　 /　 [Detailed contents](../CONTENTS.md)

# 9　Partitioning and data skew

## Hot partitions

A billion observations arrive. One customer produced 900 million. Ten workers split the job by customer. How much work must the busiest worker perform even if every other customer lands elsewhere?

![1,000 M rows → 900 M hot, 100 M other → 10 workers](../figures/09-partitions.svg)

An even division predicts 100 million rows per worker. The hot customer alone forces one worker to process at least nine times that average. Averages conceal the last worker that everyone waits for.

## Partial aggregates

```sql
WITH shards(customer, shard, millions) AS (
  VALUES ('hot',1,300),('hot',2,300),('hot',3,300),('other',1,100)
)
SELECT customer, SUM(millions) FROM shards GROUP BY customer ORDER BY customer;
```

**Result**　900 million hot, 100 million other

## Recap

Split the hot key into independent subgroups, compute counts and add them. The toy query shows the merge step. Whether it runs faster depends on physical scheduling, shuffle cost and the extra aggregation.

## Exercise

Can you add per-shard distinct viewer counts?

---

[Check your answer](../ANSWERS.md#answer-9)　 ·　 [Next → Query cost and pruning](10-cost.md)
