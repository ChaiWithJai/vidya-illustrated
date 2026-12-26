[Contents](../README.md)　 /　 [Detailed contents](../CONTENTS.md)

# 5　Join cardinality

## Many-to-many fanout

Order 9 includes tea and cake. It was paid with a gift card and cash. The dashboard joins both tables on order number and reports twice the revenue. Draw every match before summing.

![Tea $4, Cake $6 → Gift $3, Cash $7 → 4 pairs](../figures/05-joins.svg)

Each item meets both payments. Tea contributes four dollars twice. Cake contributes six twice. In general m lines joined with n payments for a shared key produce m × n rows for that key.

## Pre-aggregation

```sql
WITH items(id, amount) AS (VALUES (9,4),(9,6)),
pays(id, paid) AS (VALUES (9,3),(9,7)),
totals AS (SELECT id, SUM(paid) AS received FROM pays GROUP BY id)
SELECT COUNT(*), SUM(amount), MAX(received)
FROM items JOIN totals USING(id) WHERE id = 9;
```

**Result**　2 lines, $10 in items and $10 received

## Recap

The payment total is constant across these two rows, so MAX reads it once for this particular order. Across many orders aggregate each side to order grain first. SUM(DISTINCT amount) would wrongly discard two equal-priced items.

## Exercise

Replace both item prices with $5. What does SUM(DISTINCT amount) return?

---

[Check your answer](../ANSWERS.md#answer-5)　 ·　 [Next → Event time and processing time](06-time.md)
