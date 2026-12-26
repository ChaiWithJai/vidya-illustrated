[Contents](../README.md)　 /　 [Detailed contents](../CONTENTS.md)

# 17　Write, audit, publish

## Which version passed?

The daily report is due in a minute. The audit finishes at 09:58. At 09:59 a supplier sends a correction. The dashboard still carries a green check.

The publisher has a button labeled “Publish latest.” What exactly would the button put in front of customers?

![Before the correction, Revision, Contents, State, 40, Yesterday, Public, 41, File A, Passed audit](../figures/17-release-1.svg)

## An approval belongs to a version

Imagine stapling the audit result to the file the auditor actually opened. Now lay the correction beside it. Which file has the staple?

The system keeps the old report available while it writes a candidate somewhere readers can’t see. An audit examines that specific candidate. Only a successful promotion moves the public pointer.

![After the correction, Revision, Contents, State, 40, Yesterday, Public, 41, File A, Passed audit, 42, File B, Waiting](../figures/17-release-2.svg)

Look at the three pointers separately.

![The public pointer stays at 40, the audit stays at 41 and the candidate moves from revision 41 to 42.](../figures/17-release-trace.svg)

A single green flag attached to the report name loses the most important fact about the audit. It checked 41. The correction created 42.

## Checking the candidate’s identity

Give each candidate an immutable ID and record a fingerprint of its contents. The letters A and B below stand in for fingerprints. You need agreement on both fields.

```sql
WITH candidates(id, fingerprint) AS (VALUES (41,'A'),(42,'B')),
audited(id, fingerprint) AS (VALUES (41,'A'))
SELECT COUNT(*) FROM candidates JOIN audited USING(id,fingerprint)
WHERE candidates.id=42;
```

Zero rows match. Keep serving 40 while you check 42. The query answers a question about identity at the moment it runs. By itself, it cannot make publication safe.

## What can change between two commands?

Suppose the audit for 42 passes. You check 42, then a new correction creates 43 before you publish. If the second command says “publish latest,” your code has just repeated the original mistake.

![The gap between commands, Step, Candidate, Approved?, Check, 42, Yes, New correction, 43, Pending, Publish latest, 43, No](../figures/17-release-3.svg)

Make the storage system check the expected version and move the pointer in one atomic operation. If the expected version changed, leave the pointer alone. In the resulting log, a reviewer should be able to follow a public version back to the exact bytes the auditor saw.

## Exercise

An engineer reuses ID 41 with different content. What catches it?

---

[Check your answer](../ANSWERS.md#answer-17)　 ·　 [Next → Measuring return visits](18-feedback.md)
