[Book](../README.md) · [Contents](../CONTENTS.md) · [Offline edition](../README.md#take-the-picture-test-offline)

# 7　Idempotent pipelines

## The supplier who called back

Accounts payable has three messages and enough money to pay the right bills once. Supplier A asks whether invoice 7 arrived. The clerk says yes. A minute later supplier B asks the same question.

Read the inbox in arrival order. The last message came after a network timeout.

![Inbox in order. A7 for $10, B7 for $7, A7 for $10.](../figures/07-replay-1.svg)

Would you release $10, $17 or $27? Give each amount a plausible explanation before choosing.

## How much can one number tell you?

Pay every message and the total is $27. Keep the first invoice numbered 7 and the total falls to $10. In the second case, the clerk has thrown out a bill from a supplier who never received a payment.

Each supplier prints its own invoice numbers. Draw a line under the supplier name and number together. Under this agreement, that pair identifies a debt.

![A7 arrives first and third. Both copies lead to one debt for $10. The second delivery belongs to B7, worth $7.](../figures/07-replay-trace.svg)

Read the result once per debt.

![Two deliveries for A7 lead to one $10 bill. B7 contributes $7.](../figures/07-replay-2.svg)

## Playing the batch again

Imagine a crash after the warehouse writes the result but before the sender gets confirmation. The whole inbox arrives again. How many rows should the payment list contain?

![Replaying maps both debts back to their original keys.](../figures/07-replay-3.svg)

A pipeline is **idempotent** when repeating the same input leaves the intended result unchanged. Rebuilding a list of two debts is one part of the job. Sending money twice from that list would still be a failure. A payment service needs its own record of what it has already sent.

## Selecting one version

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

The output is three deliveries, two debts and 1,700 cents. The query chooses the last arrival for each key. It works here because both copies agree.

In a test, check the supplier and invoice number together for uniqueness and missing values. Also check the amounts against the source. A tidy list can contain a wrong bill.

## Exercise

The retry says $11 instead. Should it win?

---

[← Previous chapter](06-time.md) · [Check your answer](../ANSWERS.md#answer-7)　 ·　 [Next → Backfills and dependencies](08-backfills.md)
