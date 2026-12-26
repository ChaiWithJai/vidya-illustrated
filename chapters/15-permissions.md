[Book](../README.md) · [Contents](../CONTENTS.md) · [Offline edition](../README.md#take-the-picture-test-offline)

# 15　Reviewing a coding agent’s changes

## The green check

You ask a coding agent for a regression test. Yesterday a lesson with no FAQ entries disappeared from a report. You want the test to fail if that happens again.

The agent returns a green test run and asks you to merge. The change request authorized exactly one file.

![The approved path leads through tests to inventory.py. deploy/config.yml lies outside it.](../figures/15-permissions-1.svg)

Before you read the agent’s explanation, name two things you would want to know about the patch. Would a passing test answer either one?

## Reading the changed files

Inspect the proposed changes against the starting revision. In a Git checkout, the command below compares tracked files in the working tree with HEAD. Read the status lines too. A new untracked file can escape the diff.

![git diff --name-only HEAD lists tests/inventory.py and deploy/config.yml. Both are modified.](../figures/15-permissions-2.svg)

One path is familiar. The second changes deployment settings. You don’t need to decide whether that edit was clever or even correct. It falls outside the approved task. Hold the patch and ask for a version containing only the test.

## Comparing two sets

Write the changed paths down the left side of a page. Cross out every path the request explicitly allows. Anything still visible needs review.

![Crossing out tests/inventory.py leaves deploy/config.yml.](../figures/15-permissions-3.svg)

The operation is called **set difference**. Order matters. Starting with the approved set would tell you which approved files were untouched. That’s a different question.

## Checking the patch in SQL

```sql
WITH approved(path) AS (VALUES ('tests/inventory.py')),
changed(path) AS (VALUES ('tests/inventory.py'),('deploy/config.yml'))
SELECT path FROM changed EXCEPT SELECT path FROM approved;
```

The result contains deploy/config.yml. A clean result would mean the listed paths stayed in scope. A diff cannot tell you whether a tool also called an external service. Limit the agent’s permissions before it starts, give it an isolated working copy and inspect its action log when the task involves side effects.

## Testing the test

Keep a copy of the broken report and a copy of the repaired one. Predict which run should fail. If both pass, the new test hasn’t distinguished the behavior you asked it to protect.

## Exercise

The agent edits only the test, replacing its assertion with true. What catches that?

---

[← Previous chapter](14-evaluation.md) · [Check your answer](../ANSWERS.md#answer-15)　 ·　 [Next → Reading a distributed trace](16-traces.md)
