[Contents](../README.md)　 /　 [Detailed contents](../CONTENTS.md)

# 2　Many-to-many relationships

## Settlement allocation

“What did each song earn in June?” asks the interviewer.

Stop the pencil. Ask **which date puts a payment in June, and what counts as a song?**

![One $32 settlement is allocated to recordings A and B in shares of $24 and $8.](../images/cash.svg)

For this fictional service, finance chooses bank settlement date and recording ID. A listener plays music in May. In June, a $32 payment arrives for two recordings. The contract assigns three quarters to A and one quarter to B. Joining the whole payment to each recording would conjure $32 out of thin air.

## Reconciling weights

```sql
WITH cash(id, paid, cents) AS (
  VALUES (81,'2026-06-04',3200), (82,'2026-07-04',800)
), shares(id, recording, quarters) AS (
  VALUES (81,'A',3), (81,'B',1), (82,'A',4)
)
SELECT recording, SUM(cents * quarters / 4) AS allocated_cents
FROM cash JOIN shares USING(id)
WHERE paid >= '2026-06-01' AND paid < '2026-07-01'
GROUP BY recording ORDER BY recording;
```

## Recap

One allocation row represents one settlement and recording pair. A gets 2,400 cents and B gets 800. Together they match the bank. Check that each payment’s weights add to four quarters before allocating.

## Exercise

Replace 3,200 cents with 3,201. Who gets the last penny?

---

[Check your answer](../ANSWERS.md#answer-2)　 ·　 [Next → Run-length encoding](03-video.md)
