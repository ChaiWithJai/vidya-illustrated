[Contents](../README.md)　 /　 [Detailed contents](../CONTENTS.md)

# 9　Partitioning and data skew

## The last busy worker

Ten workers start a billion-row export together. Nine finish in time for lunch. One is still working at dinner. The job planner promised a hundred million rows per worker.

The planner divided the total by ten. The program divided the records by customer. One customer sent 900 million rows.

![One worker has 900 million rows. The others split 100 million equally. The average is 100 million.](../figures/09-partitions-1.svg)

## The busiest worker sets the pace

The picture gives the largest customer a worker to itself. Even in this favorable arrangement, that worker gets nine times the average. If every worker processes a million rows a minute and there’s no overhead, the job takes at least 900 minutes.

Double the number of workers. What happens to that lower bound? As long as one customer has to stay together, the 900 million rows still go to one worker. This uneven distribution is called **skew**.

## Splitting one customer

The customer only wants a count of events. Number the large customer’s records and send successive records to three different groups in rotation. Each group counts locally. Now only three small answers need to meet.

![Partial counts in millions, Group 1, Group 2, Group 3, 300, 300, 300, Combined, 300 × 3, 900](../figures/09-partitions-2.svg)

The longest of these three tasks now takes 300 minutes at the same rate, assuming three available workers. Real jobs pay for reading, moving and combining the data. Measure those costs before promising a threefold speedup.

## Combining counts

```sql
WITH shards(customer, shard, millions) AS (
  VALUES ('hot',1,300),('hot',2,300),('hot',3,300),('other',1,100)
)
SELECT customer, SUM(millions) FROM shards GROUP BY customer ORDER BY customer;
```

The results are 900 million for the large customer and 100 million for everyone else combined. Adding works because each event went to exactly one group.

Change the question to “How many people watched?” and look at the names before adding.

![Viewers by group, Group 1, Ana and Bo, 2, Group 2, Bo and Cy, 2, Together, Ana, Bo, Cy, 3](../figures/09-partitions-3.svg)

## Exercise

Can you add per-shard distinct viewer counts?

---

[Check your answer](../ANSWERS.md#answer-9)　 ·　 [Next → Query cost and pruning](10-cost.md)
