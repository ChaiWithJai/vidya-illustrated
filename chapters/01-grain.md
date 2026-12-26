[Book](../README.md) · [Contents](../CONTENTS.md) · [Offline edition](../README.md#take-the-picture-test-offline)

# 1　Fact tables and grain

## A sale at the bookshop

At closing time, Rosa finds three answers to a question she thought was easy. How many sales did the shop make this afternoon?

Only one customer came in. Here’s what she took home.

![Receipt 17 lists two Atlases and one Maps. Three physical books sit beside it.](../figures/01-grain-1.svg)

Count the books with your finger. Now count how many times the clerk typed a title. Which count would you use to order replacements?

## What one row means

The bank counted one payment, the clerk counted two lines and the stockroom counted three books. The clerk typed Atlas once and pressed the quantity key. That small shortcut explains the difference between the paper receipt and the stack of books. The first line stands for two physical copies.

A table’s **grain** tells you what one row represents. Say the whole sentence aloud. “One row records one title line on one receipt.” The second half matters. Tomorrow’s first customer can also have a line 1.

![Both Atlases share the top line. The Maps copy has its own line.](../figures/01-grain-2.svg)

Suppose you find two lines labeled Atlas. Would you merge them? One might be a signed edition at a different price. Keeping the line number lets you defer that decision.

### One more Atlas

The customer changes her mind at the till and takes one more Atlas. The clerk presses the quantity key again. Trace the new book back to the receipt. Does either line number change?

![Three Atlases on line 1 and one Maps on line 2. Four copies in all.](../figures/01-grain-extra.svg)

## Counting payments

Go back to the original three books. The bank recorded one payment. Could you prove that from the two receipt lines? Try to invent a way to pay for exactly the same books that would change the bank’s answer.

![The same three books can be paid for by card alone or by card and cash.](../figures/01-grain-3.svg)

A checkout system usually gives payments their own identifiers. A receipt can link the records, but counting receipts only tells you how many receipts you have. The next query deliberately stops there.

## Counting units in SQL

```sql
WITH lines(receipt, line, qty) AS (VALUES (17,1,2),(17,2,1))
SELECT COUNT(DISTINCT receipt), COUNT(*), SUM(qty) FROM lines;
```

Read the three expressions from left to right. The first ignores repeated receipt numbers. The second counts both lines. The third opens the packages and counts the copies inside. The result is **1, 2, 3**.

Before you hand off the report, replace the heading “sales” with the unit the recipient requested. If the bank wants cleared payments, ask for the payment records.

## Exercise

Return to the original three books. Add one more copy to line two. Which counts change?

---

[Check your answer](../ANSWERS.md#answer-1)　 ·　 [Next → Allocating cash to recordings](02-cash.md)
