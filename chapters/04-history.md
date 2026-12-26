[Contents](../README.md)　 /　 [Detailed contents](../CONTENTS.md)

# 4　Slowly changing dimensions

## Versioned records

Ada upgrades from Free to Pro, walks away, then returns to Pro. Customer support asks how long her first Pro membership lasted. A table containing only her current plan cannot tell you.

![Free · day 1 → Pro · day 3, Free · day 8 → Pro · day 12](../figures/04-history.svg)

The plan catalog needs two names. The history needs four periods. A type 2 dimension keeps versions of the entity. Here each input is already a change. For repeated daily observations use the run detector from chapter 3 first.

## As-of joins

```sql
WITH changes(day, plan) AS (
  VALUES (1,'Free'), (3,'Pro'), (8,'Free'), (12,'Pro')
), history AS (
  SELECT day, LEAD(day) OVER (ORDER BY day) AS stop, plan FROM changes
)
SELECT day, stop, plan FROM history
WHERE day <= 8 AND (8 < stop OR stop IS NULL);
```

**Result**　day 8, stop 12, Free

## Recap

An event on day eight belongs to Free. An inclusive end would match the old Pro period too. The first Pro visit lasted five days. An open end describes the latest known version.

## Exercise

A correction adds Enterprise on day six. Which period must shrink?

---

[Check your answer](../ANSWERS.md#answer-4)　 ·　 [Next → Join cardinality](05-joins.md)
