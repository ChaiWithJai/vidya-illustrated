[Book](../README.md) · [Contents](../CONTENTS.md) · [Offline edition](../README.md#take-the-picture-test-offline)

# 16　Reading a distributed trace

## A thousand milliseconds in nine hundred

A learner waits 900 milliseconds for an answer. Search reports 600 milliseconds of work. A second service spends 400 looking up lesson details.

The incident report says the learner waited a full second for those two services. Where did the extra hundred milliseconds come from?

![Parent 0–900 ms. Search 0–600 ms. Lookup 300–700 ms.](../figures/16-traces-1.svg)

## What ran at the same time?

Read the bars against the same clock. Search starts first. At 300 ms the lookup starts. At 600 ms search ends. The lookup continues alone for another 100 ms.

Cover the top bar. Mark every instant when at least one worker was busy. How far does your mark run?

![Search alone 0–300 ms, both 300–600, lookup alone 600–700, unaccounted 700–900.](../figures/16-traces-2.svg)

The two workers share 300 ms. Adding their durations counts that interval twice. Subtract it once and you get 600 + 400 − 300 = **700 ms** of elapsed time covered by the two spans. The 1,000 ms figure still tells you how much combined worker time they used.

## The last 200 milliseconds

There are no child spans here for the time between 700 and 900. It might include response formatting, a queue or a call nobody recorded. A blank space in the trace tells you where to look next.

Imagine the answer must wait for both workers. Search gets 100 ms faster. Which worker now finishes last?

![Reducing search by 100 ms does not move the last finish at 700 ms.](../figures/16-traces-3.svg)

The pair still finishes at 700. A faster worker can reduce compute time without getting the answer to the learner any sooner.

## Measuring overlap

```sql
WITH spans(a,b,c,d) AS (VALUES (0,600,300,700))
SELECT (b-a)+(d-c), MAX(0,MIN(b,d)-MAX(a,c)) FROM spans;
```

The later start and the earlier finish bound the shared interval. If the intervals are disjoint, taking the maximum with zero prevents a negative overlap. With three or more spans, merge overlapping intervals before adding lengths. Otherwise a stretch shared by three workers can be subtracted too often.

## Exercise

Restore the original search time of 600 ms. Now let the lookup end at 500 ms. How much wall time did you save?

---

[← Previous chapter](15-permissions.md) · [Check your answer](../ANSWERS.md#answer-16)　 ·　 [Next → Write, audit, publish](17-release.md)
