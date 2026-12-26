[Contents](../README.md)　 /　 [Detailed contents](../CONTENTS.md)

# 8　Backfills and dependencies

## Partition readiness

Wednesday finished loading before Tuesday. The team wants to publish every daily report through Wednesday.

**What does a green Wednesday tell you about Tuesday?**

![Monday and Wednesday have complete inputs. Tuesday is missing a price partition.](../images/airflow.svg)

A partition is a slice of a table, here one day. Each daily report needs orders and prices for its own date. Start from the calendar of expected days. Starting from successful loads alone could hide a missing day.

## Checking upstream completeness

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

## Recap

Monday and Wednesday can each publish an independent daily result. Tuesday waits. If Wednesday contains a running balance, the answer changes. It depends on Tuesday’s closing balance as well.

## Exercise

Load Tuesday’s orders again and add a weather file. Can Tuesday publish?

---

[Check your answer](../ANSWERS.md#answer-8)　 ·　 [Next → Partitioning and data skew](09-partitions.md)
