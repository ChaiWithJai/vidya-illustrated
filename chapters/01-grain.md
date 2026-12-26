[Contents](../README.md)　 /　 [Detailed contents](../CONTENTS.md)

# 1　Fact tables and grain

## Receipt lines and payments

A reader buys two copies of one book and one copy of another. One payment clears. How many sales did the shop make? The receipt printer, the stockroom and the bank can all give defensible answers.

![Receipt 17 → 2 × Atlas, 1 × Maps → 1 payment, 2 lines, 3 books](../figures/01-grain.svg)

The grain of a fact table is a sentence about one row. At checkout one row represents a receipt line. At the bank one row represents a payment. In the warehouse a pick can represent a physical copy. Choose the sentence before choosing a key.

## Counting units

```sql
WITH lines(receipt, line, qty) AS (VALUES (17,1,2),(17,2,1))
SELECT COUNT(DISTINCT receipt), COUNT(*), SUM(qty) FROM lines;
```

**Result**　1 receipt, 2 lines, 3 copies

## Recap

Put the receipt total on both lines and a sum pays the shop twice. Either keep the money at payment grain or specify an allocation. That decision drives the next example.

## Exercise

Add one more copy to line two. Which counts change?

---

[Check your answer](../ANSWERS.md#answer-1)　 ·　 [Next → Many-to-many relationships](02-cash.md)
