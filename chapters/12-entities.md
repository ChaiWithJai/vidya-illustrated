[Contents](../README.md)　 /　 [Detailed contents](../CONTENTS.md)

# 12　Matching supplier records

## Which North Star sent the bill?

A purchasing clerk types North Star into the payment system. Two accounts appear. The Portland supplier sells fixtures. The York supplier installs them. Both worked on the same store.

The clerk has two documents. One came through email. The other came through a supplier portal that recorded a verified account ID.

![Incoming documents, Document, Printed name, Verified ID, 1, north star, Missing, 2, North Star, V42](../figures/12-entities-1.svg)

You can make the two names look identical by converting them to lowercase. Have you learned anything new about where the money should go?

## Making a shortlist

A name is useful for finding candidates. It is weak evidence for choosing between them. Preserve the original spelling for the reviewer and use a second field for the lookup.

![Supplier registry, Account, Name, Office, V17, North Star, Portland, V42, North Star, York](../figures/12-entities-2.svg)

Match each document against both rows. First cross out any mismatched names. You should still have four pairs. Now use a verified ID wherever one exists.

![Candidate accounts, Document, V17, V42, 1, Possible, Possible, 2, Ruled out, Verified](../figures/12-entities-3.svg)

## Knowing when to stop

Document 1 has two candidates. Hold it for confirmation through an established supplier channel. Document 2 has one account supported by the portal. Matching a supplier still leaves ordinary payment approvals in place.

A single name match can also be misleading. A new supplier may be missing from the registry. The number of candidates tells you how crowded the shortlist is. It cannot certify that the right account is on it.

## Counting candidates

```sql
WITH registry(id, name) AS (VALUES ('V17','North Star'),('V42','North Star')),
docs(doc, name, vendor) AS (VALUES (1,'north star',NULL),(2,'North Star','V42'))
SELECT doc, COUNT(*) FROM docs d JOIN registry r ON lower(d.name)=lower(r.name)
 AND (d.vendor IS NULL OR d.vendor=r.id) GROUP BY doc ORDER BY doc;
```

The result gives two candidates for document 1 and one for document 2. The condition allows either candidate when the ID is missing. A supplied but unknown ID behaves differently. Follow that document through the inner join in the exercise.

## Exercise

Add a document with a nonexistent vendor ID. How can you see zero?

---

[Check your answer](../ANSWERS.md#answer-12)　 ·　 [Next → Search results and inventory counts](13-inventory.md)
