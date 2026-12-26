[Contents](../README.md)　 /　 [Detailed contents](../CONTENTS.md)

# 13　Search results and inventory counts

## Where did the FAQs go?

Support wants to rebuild the search index before tomorrow’s class. Yesterday the course inventory showed 15 entries. Today the lesson report shows 12. The entire FAQ row has vanished.

You have time for one check before the rebuild starts. Would you search for a familiar question, count the lesson again, or open the full inventory?

![The report attached to the ticket, Day 1, Entries, Unit, Lesson text, 8, Chunks, Slides, 4, Pages, Total, 12, Rows](../figures/13-inventory-1.svg)

## Two explanations for twelve

Maybe three FAQ entries never loaded. Or perhaps all three are in the warehouse and none belongs to Day 1. Both explanations predict the report you just saw.

A search for a familiar question might return one excellent answer. It can’t tell you how many rows were eligible. Even the best match could be a passage from a slide. You need a count by source type for the whole collection.

![What each explanation predicts, If the FAQs…, All FAQ rows, Day 1 FAQs, Never loaded, 0, 0, Lack a lesson, 3, 0](../figures/13-inventory-2.svg)

The warehouse returns eight chunks, four slide pages and three FAQs. The three entries exist. Next, inspect their lesson fields. An entry can have a different lesson, or it can have no lesson at all. Those cases call for different follow-up questions.

## Following the three entries

![Inspect the lesson field, FAQ ID, Lesson slug, Equals day-1?, F1, NULL, Unknown, F2, NULL, Unknown, F3, NULL, Unknown](../figures/13-inventory-3.svg)

Trace the same IDs through the filter. The records still exist in the full collection.

![Eight text records and four slide pages remain. The three FAQ records are excluded because they have no lesson slug.](../figures/13-inventory-trace.svg)

A slug is the short identifier a report uses to select a lesson. Here a missing value means we have no recorded lesson assignment. SQL keeps a row in a WHERE clause only when the condition is true. None of the three comparisons is true.

Should you assign all three to Day 1? Ask the course editor first. Some questions apply to the entire course. A missing lesson tag might be deliberate.

## An absent row and a zero

Run the lesson filter before grouping. Which FAQ records will the grouping step see? None. There’s nothing left to form an FAQ group.

Instead, keep every source row and count Day 1 membership in a separate column. F1 contributes one to the inventory and zero to the lesson. Repeat that step for F2 and F3.

![Two ways to display Day 1, Type, Filter first, Count inside, Chunks, 8, 8, Slides, 4, 4, FAQs, No row, 0](../figures/13-inventory-4.svg)

If the FAQs had never loaded, even the second approach would lack a group. Start from a list of expected source types when the report must always include every category.

## Checking the inventory

```sql
WITH corpus(id, kind, slug) AS (
  VALUES ('C1','chunk','day-1'), ('C2','chunk','day-1'),
         ('C3','chunk','day-1'), ('C4','chunk','day-1'),
         ('C5','chunk','day-1'), ('C6','chunk','day-1'),
         ('C7','chunk','day-1'), ('C8','chunk','day-1'),
         ('S1','slide','day-1'), ('S2','slide','day-1'),
         ('S3','slide','day-1'), ('S4','slide','day-1'),
         ('F1','faq',NULL), ('F2','faq',NULL),
         ('F3','faq',NULL)
)
SELECT kind, COUNT(*) AS inventory,
       SUM(CASE WHEN slug = 'day-1' THEN 1 ELSE 0 END) AS lesson
FROM corpus GROUP BY kind ORDER BY kind;
```

The FAQ row reads **3 in inventory, 0 in the lesson**. The other two groups contribute 12 to both totals. The query counts separate records, so you can inspect the same IDs you used to explain the result.

In [Lab 03](https://chaiwithjai.com/labs/senior-ai-analytics-engineering/03-course-grounded-snowflake-agent#semantic-view), save the direct SQL counts and compare them with the semantic view by type under the same filters. Save the unfiltered and lesson results separately. A mismatch within a scope deserves investigation. A change between scopes can be entirely correct.

Tell support what you know. All three FAQ entries are present in the warehouse. Their lesson fields explain the report. That evidence gives you no reason to rebuild the index. It also leaves a separate question open. Can a student retrieve the intended answer right now? Test that with a known question and its expected source.

## A change from the course editor

The editor assigns F2 to Day 1. Predict both totals. Then imagine the loader replaces F3 with another copy of F1. Which check would catch the substitution?

---

[Check your answer](../ANSWERS.md#answer-13)　 ·　 [Next → Precision and recall](14-evaluation.md)
