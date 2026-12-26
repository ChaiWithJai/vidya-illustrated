[Contents](../README.md)　 /　 [Detailed contents](../CONTENTS.md)

# 7　Idempotent pipelines

## Duplicate deliveries

Supplier A sends invoice 7 for $10. Supplier B sends invoice 7 for $7. A network retry delivers A’s message again.

**Do you owe $10, $17 or $27?**

![A7 for $10, B7 for $7 and a second A7 for $10 collapse to two invoices worth $17.](../images/invoice.svg)

A clerk crosses out every 7 after the first. Supplier B objects. Their invoice number starts a fresh sequence in their own shop. Put the shop name on the ticket before looking for repeats.

## Selecting a version

```sql
WITH inbox(vendor, invoice, cents, arrival) AS (
  VALUES ('A',7,1000,1), ('B',7,700,2), ('A',7,1000,3)
), ranked AS (
  SELECT *, ROW_NUMBER() OVER (
    PARTITION BY vendor, invoice ORDER BY arrival DESC
  ) AS position FROM inbox
)
SELECT (SELECT COUNT(*) FROM inbox) AS deliveries,
       COUNT(*) AS invoices, SUM(cents) AS owed
FROM ranked WHERE position = 1;
```

## Recap

Three deliveries yield two invoices worth 1,700 cents. Run the same batch again and the total should stay put. That property is called idempotency. In dbt, check that the output key is unique and its components are present. Also test the amount. A unique table can still be wrong.

## Exercise

The retry says $11 instead. Should it win?

---

[Check your answer](../ANSWERS.md#answer-7)　 ·　 [Next → Backfills and dependencies](08-backfills.md)
