[Contents](../README.md)　 /　 [Detailed contents](../CONTENTS.md)

# 1　Fact tables and grain

## A sale at the bookshop

At closing time, Rosa finds three answers to a question she thought was easy. How many sales did the shop make this afternoon?

The bank says one. The clerk says two. The stockroom says three. Only one customer came in. Here’s what she took home.

![Receipt 17, Line 1 • Atlas, Atlas, Atlas, Line 2 • Maps, Maps, —](../figures/01-grain-1.svg)

Cover the numbers in the story. Count the books with your finger. Now count how many times the clerk typed a title. Which count would you use to order replacements?

## What one row means

The clerk typed Atlas once and pressed the quantity key. That small shortcut explains the difference between the paper receipt and the stack of books. The first line stands for two physical copies.

A table’s **grain** tells you what one row represents. Say the whole sentence aloud. “One row records one title line on one receipt.” The second half matters. Tomorrow’s first customer can also have a line 1.

![Three ways to count receipt 17, Receipt numbers, 17, 1 receipt, Lines on 17, 1 and 2, 2 lines, Copies on 17, 2 + 1, 3 books](../figures/01-grain-2.svg)

Suppose you find two lines labeled Atlas. Would you merge them? One might be a signed edition at a different price. Keeping the line number lets you defer that decision.

## Counting payments

The bank happened to record one payment. Could you prove that from the two receipt lines? Try to invent a way to pay for exactly the same books that would change the bank’s answer.

![Same bag of books, Monday, Card, 1 payment, Tuesday, Cash + card, 2 payments, Both visits, 2 lines, 3 books](../figures/01-grain-3.svg)

A checkout system usually gives payments their own identifiers. A receipt can link the records, but counting receipts only tells you how many receipts you have. The next query deliberately stops there.

## Counting units in SQL

```sql
WITH lines(receipt, line, qty) AS (VALUES (17,1,2),(17,2,1))
SELECT COUNT(DISTINCT receipt), COUNT(*), SUM(qty) FROM lines;
```

Read the three expressions from left to right. The first ignores repeated receipt numbers. The second counts both lines. The third opens the packages and counts the copies inside. The result is **1, 2, 3**.

Before you hand off the report, replace the heading “sales” with the unit the recipient requested. If the bank wants cleared payments, ask for the payment records.

## Exercise

Add one more copy to line two. Which counts change?

---

[Check your answer](../ANSWERS.md#answer-1)　 ·　 [Next → Allocating cash to recordings](02-cash.md)
