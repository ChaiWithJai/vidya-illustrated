[Contents](../README.md)　 /　 [Detailed contents](../CONTENTS.md)

# 18　Feedback and evaluation bias

## Observation windows

Ten people joined yesterday. None returned within 30 days yet. Counting them all as failures makes a growing product look worse every week.

![New viewers → Window open, Window closed → Pending, Scorable](../figures/18-feedback.svg)

Define a return as later-day playback with an annotated jump within 30 days. Use a measured viewer and lesson pair as the unit. For a fixed-window comparison, wait until each pair has had the entire opportunity.

## Mature cohorts

```sql
WITH pairs(age_days, return_day) AS (
  VALUES (40,3),(35,NULL),(50,0),(4,NULL),(5,2)
)
SELECT COUNT(*), SUM(CASE WHEN return_day BETWEEN 1 AND 30 THEN 1 ELSE 0 END)
FROM pairs WHERE age_days>=30;
```

**Result**　3 mature pairs and 1 qualifying return

## Recap

The same-day jump is excluded. Two pairs are still pending under this reporting rule, including an early success. Counting only early successes while ignoring early failures would inflate the result. A return can reflect usefulness or confusion. Ask what the viewer needed.

## Exercise

Add 100 new pairs today. What changes?

---

[Check your answer](../ANSWERS.md#answer-18)
