[Contents](../README.md)　 /　 [Detailed contents](../CONTENTS.md)

# 13　Retrieval and aggregation

## Inventory and search results

A librarian counts 15 tickets. The lesson report counts 12. “Three missing,” says Pip. “Missing from *where*?” asks a colleague.

Eight chunks and four slides carry a Day 1 stamp. Three FAQ cards have no stamp. **How many tickets should you find if you open only the Day 1 drawer?**

![Eight chunks and four slides appear in both counts. Three FAQs appear only in the full collection.](../images/faq.svg)

A search box ranks likely answers. An inventory counts eligible rows. To check the inventory, put the whole collection and the lesson side by side. Keep the filter inside the second count so you can still see the FAQ group.

## Counting across scopes

```sql
WITH corpus(kind, slug, n) AS (
  VALUES ('chunk','day-1',8), ('slide','day-1',4), ('faq',NULL,3)
)
SELECT kind, SUM(n) AS inventory,
       SUM(CASE WHEN slug = 'day-1' THEN n ELSE 0 END) AS lesson
FROM corpus GROUP BY kind ORDER BY kind;
```

## Recap

Each row in this tiny fixture stands for a stack of n tickets. With individual tickets you would count rows instead. The second column adds to 15 and the third to 12. A WHERE filter applied before grouping would remove the FAQ group entirely. That distinction matters when a dashboard draws a zero.

## Exercise

Stamp one FAQ with day-1. How do the two totals change?

---

[Check your answer](../ANSWERS.md#answer-13)　 ·　 [Next → Precision and recall](14-evaluation.md)
