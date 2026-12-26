[Contents](../README.md)　 /　 [Detailed contents](../CONTENTS.md)

# 6　Event time and processing time

## Arrival delay

At 23:59 a shop takes an order. The network reconnects at 00:04. The warehouse writes a row. On which day should it appear?

![23:59 order → 00:00 cutoff → 00:04 arrival](../figures/06-time.svg)

Sales uses the event timestamp. Operations measures the delay until the warehouse saw it. Keep both timestamps and state the time zone. A five-minute delay can cross an accounting boundary.

## Repairing a window

```sql
WITH orders(event_at, seen_at) AS (
  VALUES ('2026-06-30 23:59:00','2026-07-01 00:04:00')
)
SELECT DATE(event_at), DATE(seen_at),
       unixepoch(seen_at)-unixepoch(event_at) FROM orders;
```

**Result**　June 30, July 1, 300 seconds

## Recap

A job scanning only July events will miss this June order. Discover new arrivals using the ingestion clock and recompute affected event days. A watermark is a policy about when to advance. Decide what happens to arrivals behind it.

## Exercise

A 48-hour repair window closes before this device reconnects. How do you preserve the sale?

---

[Check your answer](../ANSWERS.md#answer-6)　 ·　 [Next → Idempotent pipelines](07-replay.md)
