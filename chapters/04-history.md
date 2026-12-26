[Contents](../README.md)　 /　 [Detailed contents](../CONTENTS.md)

# 4　Slowly changing dimensions

## Ada’s first subscription

Ada wants credit for an outage on day 8. Support can see that she pays for Pro today. Only Pro members qualify for the credit. Should support approve it?

Here are the changes that took effect at the start of each day. Assume each change stays in force until the next one.

![Change log, Day 1, Free, Joined, Day 3, Pro, Upgrade, Day 8, Free, Downgrade, Day 12, Pro, Upgrade](../figures/04-history-1.svg)

If you keep only the newest row, Ada seems to have been on Pro forever. If you keep only the distinct plan names, you lose the fact that she came back. Where have you seen that happen before?

## From changes to periods

Chapter 3 separated visits to the same screen. Do the same for Ada’s plan. Take the date from the next row and pencil it in beside the current one. That gives you the first day the current plan no longer applies.

![Free on days 1–2, Pro on 3–7, Free on 8–11, then Pro again from day 12.](../figures/04-history-2.svg)

The first Pro period runs through days 3, 4, 5, 6 and 7. That’s five days. Subtraction gives the same answer, 8 − 3. We call this a **half-open interval** because it includes its start and excludes its end.

## Looking up a plan on day 8

If both ends counted, a support ticket opened on day 8 would find two plans. Underline the word “before” in the second test below.

![Which version owns day 8?, Period, Starts by 8?, 8 before end?, Pro 3–8, Yes, No, Free 8–12, Yes, Yes, Pro 12–…, No, Open](../figures/04-history-3.svg)

A type 2 slowly changing dimension keeps a row for each version of an entity. An **as-of join** finds the version in effect when an event happened. For this one customer, the event is a single date.

## Finding the next change

```sql
WITH changes(day, plan) AS (
  VALUES (1,'Free'), (3,'Pro'), (8,'Free'), (12,'Pro')
), history AS (
  SELECT day, LEAD(day) OVER (ORDER BY day) AS stop, plan FROM changes
)
SELECT day, stop, plan FROM history
WHERE day <= 8 AND (8 < stop OR stop IS NULL);
```

The result is Free from day 8 up to day 12. Under the stated policy, the outage falls outside the first paid term. The open end on the last row means we have no later change on record.

With multiple customers, compute the next change separately for each customer. If two changes can happen on the same day, ask for timestamps or a source sequence. A date alone can’t tell you which came first.

## Exercise

A correction adds Enterprise on day six. Which period must shrink?

---

[Check your answer](../ANSWERS.md#answer-4)　 ·　 [Next → Joining orders and payments](05-joins.md)
