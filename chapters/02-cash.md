[Contents](../README.md)　 /　 [Detailed contents](../CONTENTS.md)

# 2　Allocating cash to recordings

## What did the song earn in June?

An interviewer draws two boxes on a whiteboard. One says May. One says June. A listener played a track in May, and the service deposited the money in June.

Before you draw a table, point to one of the boxes. What would you need to know to defend your choice?

![Two dates for one transaction, May, Playback, Track A, June 4, Deposit 81, $32](../figures/02-cash-1.svg)

Ask whether finance wants earnings from plays or cash received. Ask whether a live performance and a studio take count as the same song. In this fictional service, finance wants cash by settlement date and by recording ID. A live take gets its own ID.

## One deposit for two recordings

Deposit 81 also covers recording B. The bank statement gives you the total. The contract gives you the split. You join the bank row to both contract rows and send a draft to finance.

![Draft statement, Recording A, Deposit 81, $32, Recording B, Deposit 81, $32, Reported, Two lines, $64](../figures/02-cash-2.svg)

Finance sends back a single question. “Where did the other $32 come from?”

Both lines point to a real payment. Neither line has a claim on the whole payment. To see the distinction, cut the deposit into four equal pieces. The contract gives A three pieces and B one.

![Deposit 81 split into four equal $8 shares. A has three shares and B has one.](../figures/02-cash-3.svg)

## Reconciling the deposit

Each piece is $8. The allocated amounts are $24 and $8. Together they give back the original $32. Check that equality **for each deposit**. If one deposit runs $8 high and another runs $8 low, the monthly total still looks perfect.

The relationship works in both directions. Deposit 81 covers A and B. Recording A appears again in deposit 82. One row of the allocation table therefore represents a recording’s share of a particular deposit.

## Selecting a settlement month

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

The July payment belongs to A, too. The upper bound keeps it out of June. The query returns A with 2,400 cents and B with 800.

An inner join can silently lose a deposit that has no contract rows. Start a separate check at the bank statement and look for missing shares, repeated recording IDs and weights that fail to sum to four. Then compare the allocated cents to the deposit. The next exercise shows why the second check still matters.

## Exercise

Replace 3,200 cents with 3,201. Who gets the last penny?

---

[Check your answer](../ANSWERS.md#answer-2)　 ·　 [Next → Run-length encoding](03-video.md)
