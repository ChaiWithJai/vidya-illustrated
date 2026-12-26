[Book](../README.md) · [Contents](../CONTENTS.md) · [Offline edition](../README.md#take-the-picture-test-offline)

# 5　Joining orders and payments

## Did you charge me twice?

Mina slides her receipt across the counter. Then she turns her phone around. Her café rewards statement shows $20 in eligible spending. The receipt says $10.

The café awards one point for every dollar of food and drink, including purchases paid by gift card. There’s no promotion today. The cashier reaches for the refund button.

![Mina holds a $10 café receipt beside a $20 rewards record for the same order.](../figures/05-joins-1.svg)

**Which record would you ask to see before issuing a refund?**

In the [offline reader](../README.md#take-the-picture-test-offline), choose **Café receipt** to inspect the records in your own order.

## A split payment

The register shows two settled payments. Mina used the last $3 on her gift card and paid $7 by debit. The register collected $10. The extra $10 exists somewhere between the till and the rewards statement.

Look at the rule that produced the export. “For each item, find every payment with the same order number.” Start with the tea. Which payment has order number 9?

![Tea line L1 matches P1 and P2 because both payments say order 9.](../figures/05-joins-2.svg)

Both do. The join tells us which payments belong to the order. It tells us nothing about how much of the tea Mina paid for with the gift card.

Now let the cake follow the same rule. Predict the number of rows before you read on.

## Four matches

![Tea line L1 matches both P1 and P2. Cake line L2 also matches both payments. Four rows leave the join.](../figures/05-joins-trace.svg)

Here are the rows as they appear in the export.

![The printer repeats each item twice. The running points grow from 4 to 8 to 14 to 20.](../figures/05-joins-3.svg)

Follow the ends of the bars on the right. Four, eight, fourteen, twenty. You’ve reproduced the phone’s total without charging Mina another cent.

For one order, each of two lines met each of two payments. That makes 2 × 2 rows. A customer who pays with a single card generates 2 × 1 rows. That’s why a test with one payment would pass.

## Two sandwiches at the same price

An engineer suggests adding each distinct price once. Try it on the tea and cake. The two prices give $4 + $6. It works.

The next customer buys two different sandwiches for $5 each. How many different prices can you find?

![Two different sandwiches each have a $5 price. A list of unique prices retains just one $5.](../figures/05-joins-4.svg)

The shortcut takes five points away from this customer. A price can repeat for a perfectly good reason. To count each line once, keep its identity until you’ve finished adding the lines.

## One row per order

For this café, every item qualifies. Add up the food on each receipt. Separately add the settled payments on each receipt. Only then put the two amounts beside one another.

```sql
WITH items(ord, line, price) AS (
  VALUES (9,1,4),(9,2,6),(10,1,5),(10,2,5)
), payments(ord, payment, paid) AS (
  VALUES (9,1,3),(9,2,7),(10,3,2),(10,4,8)
), food AS (
  SELECT ord, SUM(price) AS eligible
  FROM items GROUP BY ord
), settled AS (
  SELECT ord, SUM(paid) AS collected
  FROM payments GROUP BY ord
)
SELECT ord, eligible, collected
FROM food LEFT JOIN settled USING (ord)
ORDER BY ord;
```

Both orders show $10 in eligible food and $10 paid. The left join keeps a receipt visible if the payment record is missing. Investigate a missing payment before treating it as zero.

Leave Mina’s payment alone. Correct the rewards record to ten points and check other split payments. If rewards have already posted, reconcile the existing balance before replaying the export.

## One more customer

Order 11 has one $10 soup and three payments of $2, $3 and $5. Predict the old export’s eligible spend, the amount collected and the corrected reward. Would you issue a refund?

---

[← Previous chapter](04-history.md) · [Check your answer](../ANSWERS.md#answer-5)　 ·　 [Next → Event time and processing time](06-time.md)
