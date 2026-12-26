[Vidya Illustrated](../README.md)　 /　 5 of 5

# Is Tuesday ready?

Wednesday finished loading before Tuesday. Pip wants to publish every daily report through Wednesday.

**What does a green Wednesday tell you about Tuesday?**

![Monday and Wednesday have complete inputs. Tuesday is missing a price partition.](../images/airflow.svg)

A partition is a slice of a table, here one day. Each daily report needs orders and prices for its own date. Start from the calendar of expected days. Starting from successful loads alone could hide a missing day.

### Test your prediction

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

Monday and Wednesday can each publish an independent daily result. Tuesday waits. If Wednesday contains a running balance, the answer changes. It depends on Tuesday’s closing balance as well.

### Try alone

Load Tuesday’s orders again and add a weather file. Can Tuesday publish?

<details>
<summary>Compare your reasoning</summary>

No. DISTINCT absorbs the repeated orders and the join excludes weather. Add Tuesday’s prices, rerun its checks, then rebuild any later balances that depended on it. The query assumes a load counts only after validation.

</details>

[Source notes](../SOURCES.md) · [Return to the book](../README.md)
