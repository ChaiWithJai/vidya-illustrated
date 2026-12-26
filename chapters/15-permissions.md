[Contents](../README.md)　 /　 [Detailed contents](../CONTENTS.md)

# 15　Agent permissions

## Change scope

You ask a coding agent for a regression test. Its patch changes a test and a deployment file. The test passes. Would you merge?

![Test request → Test edit, Config edit → Hold patch](../figures/15-permissions.svg)

An instruction describes intent. Enforce permissions separately. Give the agent a disposable working copy, restrict its capabilities, and compare the resulting diff with the scope approved for this task.

## Finding unauthorized changes

```sql
WITH approved(path) AS (VALUES ('tests/inventory.py')),
changed(path) AS (VALUES ('tests/inventory.py'),('deploy/config.yml'))
SELECT path FROM changed EXCEPT SELECT path FROM approved;
```

**Result**　deploy/config.yml

## Recap

A nonempty result blocks this review. This set comparison assumes trustworthy canonical paths and a complete change manifest. It cannot detect a bad edit to an allowed file. Review the actual patch and test it in isolation.

## Exercise

The agent edits only the test, replacing its assertion with true. What catches that?

---

[Check your answer](../ANSWERS.md#answer-15)　 ·　 [Next → Distributed tracing](16-traces.md)
