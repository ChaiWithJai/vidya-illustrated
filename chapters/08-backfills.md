[Book](../README.md) · [Contents](../CONTENTS.md) · [Offline edition](../README.md#take-the-picture-test-offline)

# 8　Backfills and dependencies

## Can Wednesday close?

The trading desk needs a statement through Wednesday. The scheduler says Wednesday succeeded. Tuesday’s price file has been delayed. The desk asks whether it can at least publish Wednesday’s numbers.

Before you look at the scheduler again, ask what the statement contains. Is it the value of Wednesday’s trades or the balance at the end of Wednesday?

![Three days of orders. Only Monday and Wednesday have prices.](../figures/08-backfills-1.svg)

## An independent daily report

For a daily report each column needs two inputs from its own day. Cover the Tuesday column with your hand. Can you still compute Wednesday’s value? Yes. Both files are present.

Suppose Tuesday’s orders disappear too. A list made from successful loads might now show only Monday and Wednesday. Nothing in that list tells you Tuesday was expected. Start with a calendar and look for the inputs each day requires.

![Each daily job reads just its own column. Tuesday alone waits.](../figures/08-backfills-2.svg)

Now compare the two reporting rules.

![Daily totals stand alone. For a running balance the missing Tuesday close blocks Wednesday as well.](../figures/08-backfills-trace.svg)

## A balance carried forward

Monday closes at $100. Wednesday adds $15. What should the desk print as Wednesday’s closing balance?

Try two possible values for Tuesday. Neither changes Wednesday’s files.

![Tuesday closing at $80 or $120 leads to Wednesday balances of $95 or $135 after the same $15 gain.](../figures/08-backfills-3.svg)

The daily job can be green in both worlds. The running balance depends on Tuesday. When the missing prices arrive, rebuild Tuesday and every later balance that used its close. That historical repair is a **backfill**.

## Checking the calendar

```sql
WITH days(day, seq) AS (
  VALUES ('Mon',1), ('Tue',2), ('Wed',3)
), loaded(day, source) AS (
  VALUES ('Mon','orders'), ('Mon','prices'), ('Tue','orders'),
         ('Wed','orders'), ('Wed','prices')
)
SELECT d.day,
       CASE WHEN COUNT(DISTINCT l.source) = 2
            THEN 'ready' ELSE 'wait' END AS status
FROM days d LEFT JOIN loaded l ON d.day = l.day
  AND l.source IN ('orders','prices')
GROUP BY d.day, d.seq ORDER BY d.seq;
```

The query marks Monday and Wednesday ready for independent daily values. Tuesday waits. The source filter belongs in the join so that even a day with no qualifying files stays on the calendar. Here “loaded” means the file passed validation.

## Exercise

Load Tuesday’s orders again and add a weather file. Can Tuesday publish?

---

[← Previous chapter](07-replay.md) · [Check your answer](../ANSWERS.md#answer-8)　 ·　 [Next → Partitioning and data skew](09-partitions.md)
