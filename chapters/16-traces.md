[Contents](../README.md)　 /　 [Detailed contents](../CONTENTS.md)

# 16　Distributed tracing

## Overlapping spans

A request takes 900 ms. Search takes 600 ms and a parallel metadata lookup takes 400 ms. A dashboard claims the request spent 1,000 ms waiting. Can both measurements be valid?

![Request 900 → Search 600, Lookup 400 → Overlap 300](../figures/16-traces.svg)

A trace groups work belonging to one request. Each span has a beginning and end. Add durations to describe worker time. Measure the union of intervals for elapsed time covered by those workers.

## Interval intersection

```sql
WITH spans(a,b,c,d) AS (VALUES (0,600,300,700))
SELECT (b-a)+(d-c), MAX(0,MIN(b,d)-MAX(a,c)) FROM spans;
```

**Result**　1,000 ms of work, 300 ms shared

## Recap

Subtract the overlap once to get 700 ms covered. The last 200 ms are unexplained by these spans. Instrument the remaining path before claiming a bottleneck. For three or more spans, merge intervals to avoid subtracting triple overlap too many times.

## Exercise

The lookup now ends at 500. How much wall time did you save?

---

[Check your answer](../ANSWERS.md#answer-16)　 ·　 [Next → Write-audit-publish](17-release.md)
