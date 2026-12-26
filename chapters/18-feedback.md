[Book](../README.md) · [Contents](../CONTENTS.md) · [Offline edition](../README.md#take-the-picture-test-offline)

# 18　Measuring return visits

## The week the course grew

Ten new people join the course on Thursday. On Friday the team’s 30-day return rate falls. Nobody from the earlier group has changed their behavior. How could yesterday’s signups make an older lesson look worse?

The course counts a return when a viewer comes back to the same lesson on a later day and jumps to an annotated moment within 30 days. One viewer watching two lessons creates two viewer–lesson pairs.

![A, B and C have 40, 35 and 50 days of history. D and E have 4 and 5 days.](../figures/18-feedback-1.svg)

## Who has had thirty days?

For a fixed 30-day comparison, include a pair once 30 days have elapsed since its first visit. A through C qualify. D has had four days. E has had five.

Here is the uncomfortable case. E already returned on day 2. Should we include that success now?

![A jumped on day 3. C jumped on day zero. E jumped on day 2. D and E have incomplete windows.](../figures/18-feedback-2.svg)

## An early success and an open window

Include E but exclude D and you admit recent visitors only when they help the rate. Count D as a failure and you decide the outcome before the visitor has had a chance to finish. Wait for both windows to close when comparing complete cohorts.

C jumped on the first day. That is useful activity, but the team asked about coming back on a later day. Only A qualifies among the three mature pairs.

![The mature set has one success in three. Admitting E alone gives two in four. Adding D gives two in five.](../figures/18-feedback-3.svg)

## Counting completed windows

```sql
WITH pairs(age_days, return_day) AS (
  VALUES (40,3),(35,NULL),(50,0),(4,NULL),(5,2)
)
SELECT COUNT(*), SUM(CASE WHEN return_day BETWEEN 1 AND 30 THEN 1 ELSE 0 END)
FROM pairs WHERE age_days>=30;
```

The query returns three mature pairs and one return. It assumes the input preserves a qualifying later return if one occurred. If the source stores only the first jump, a day-zero jump could hide a later visit. Check the event history before using that shortcut.

A learner might return because a demonstration was valuable or because the explanation was confusing. A return rate can show you where to ask a question. Ask a returning learner which moment they needed and what they did next.

## Exercise

Add 100 new pairs today. What changes?

---

[← Previous chapter](17-release.md) · [Check your answer](../ANSWERS.md#answer-18)
