[Contents](../README.md)　 /　 [Detailed contents](../CONTENTS.md)

# 12　Entity resolution

## Candidate matching

Two invoices say “North Star”. One is from Portland and one from York. A name match now sends a payment to the wrong account. What would convince you that two mentions are the same supplier?

![North Star → Portland, York → V17, V42](../figures/12-entities.svg)

Normalize names to generate candidates. Resolve candidates with a stable identifier from an independent registry. Preserve the original text. A missing ID leaves a genuine decision for a reviewer.

## Ambiguous candidates

```sql
WITH registry(id, name) AS (VALUES ('V17','North Star'),('V42','North Star')),
docs(doc, name, vendor) AS (VALUES (1,'north star',NULL),(2,'North Star','V42'))
SELECT doc, COUNT(*) FROM docs d JOIN registry r ON lower(d.name)=lower(r.name)
 AND (d.vendor IS NULL OR d.vendor=r.id) GROUP BY doc ORDER BY doc;
```

**Result**　Document 1 has two candidates. Document 2 has one.

## Recap

An inner join silently loses unmatched documents. A production review queue must include zero matches as well as ambiguous matches. A single name match still needs validation if names can collide.

## Exercise

Add a document with a nonexistent vendor ID. How can you see zero?

---

[Check your answer](../ANSWERS.md#answer-12)　 ·　 [Next → Retrieval and aggregation](13-inventory.md)
