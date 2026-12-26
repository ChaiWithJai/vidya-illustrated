[Contents](../README.md)　 /　 [Detailed contents](../CONTENTS.md)

# 17　Write-audit-publish

## Revision identity

Your audit passed on revision 41. A late correction creates revision 42 before publication. An approval flag still reads green. Which bytes were actually tested?

![Stage 41 → Audit 41 → Current 42](../figures/17-release.svg)

Attach the approval to an immutable candidate ID and content manifest. Compare the tested identity with the candidate at the moment of promotion. Keep ordinary readers on the previous version while checks run.

## Guarding promotion

```sql
WITH candidates(id, fingerprint) AS (VALUES (41,'A'),(42,'B')),
audited(id, fingerprint) AS (VALUES (41,'A'))
SELECT COUNT(*) FROM candidates JOIN audited USING(id,fingerprint)
WHERE candidates.id=42;
```

**Result**　0 eligible candidates

## Recap

This query explains eligibility. In a live system the check and change of the published pointer need a single atomic operation or equivalent concurrency control. Separate reads and writes leave a race.

## Exercise

An engineer reuses ID 41 with different content. What catches it?

---

[Check your answer](../ANSWERS.md#answer-17)　 ·　 [Next → Feedback and evaluation bias](18-feedback.md)
