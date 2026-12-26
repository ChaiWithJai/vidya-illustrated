[Contents](../README.md)　 /　 [Detailed contents](../CONTENTS.md)

# 6　Event time and processing time

## The sale after closing

The shop closes its June books at midnight. A minute before closing, the cashier takes an order. The payment terminal is offline. At four minutes past midnight it reconnects and sends the order to the warehouse.

A sales manager opens June’s report. An engineer opens July’s arrival log. Which one should find the order?

![June 30 sale at 23:59, midnight one minute later, arrival on July 1 at 00:04.](../figures/06-time-1.svg)

## Two clocks for one order

Both people should find it. The manager wants to know when the shop sold something. The engineer wants to know when the warehouse first saw it. One order can answer both questions if you keep both times.

For this example the shop and warehouse use UTC. Count from 23:59 to midnight, then from midnight to 00:04. You get five minutes even though the date changed.

![Where order 71 belongs, Report, June 30, July 1, Sales, Order 71, —, Arrivals, —, Order 71](../figures/06-time-2.svg)

The sale time is **event time**. The time the warehouse handles the record is **processing time**. Here we use first arrival as the processing milestone. Other systems record several milestones. Write down which one your delay measure uses.

## Repairing a closed day

A job that reads only July sales won’t pick up a June sale. Start with arrivals since the last successful load instead. Read their event dates and rebuild the affected sales days from the full source for those days.

![July 1 repair, New arrival, Order 71, 00:04, Event date, June 30, Rebuild June, Next retry, Order 71, Same sale](../figures/06-time-3.svg)

When you rebuild, write the corrected June total in place of the old one. Adding the entire corrected day to yesterday’s report would count every earlier sale twice.

## Measuring the delay

```sql
WITH orders(event_at, seen_at) AS (
  VALUES ('2026-06-30 23:59:00','2026-07-01 00:04:00')
)
SELECT DATE(event_at), DATE(seen_at),
       unixepoch(seen_at)-unixepoch(event_at) FROM orders;
```

The dates are June 30 and July 1. The delay is 300 seconds. If the shop closes its books in a different time zone, convert both instants to that business clock before choosing a sales date. The elapsed seconds stay the same.

## Exercise

A 48-hour repair window closes before this device reconnects. How do you preserve the sale?

---

[Check your answer](../ANSWERS.md#answer-6)　 ·　 [Next → Idempotent pipelines](07-replay.md)
