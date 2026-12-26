# The Illustrated Analytics Engineer

Learn analytics engineering by solving 18 illustrated cases. Start here with one receipt. You can work it out without running SQL.

## Did you charge me twice?

Mina shows you her café receipt and her rewards app. The café gives one point per dollar. The cashier reaches for the refund button.

![Order 9 shows $4 for tea and $6 for cake. The rewards app shows $20 in eligible spending.](figures/05-joins-1.svg)

**Would you issue a refund?** Pick the record you’d check first.

<details>
<summary>Check what Mina paid</summary>

The register shows $3 from a gift card and $7 from a debit card. That accounts for the $10 on the receipt. There’s no evidence of a second charge. Where did the extra points come from?

</details>

<details>
<summary>Check how the café awarded points</summary>

The rewards program takes each item and looks up every payment with the same order number. Follow the tea.

![The tea on order 9 finds two payments, P1 and P2.](figures/05-joins-2.svg)

The program credits the full $4 each time it finds a match. **How many points does the $6 cake earn?**

<details>
<summary>Trace the cake</summary>

![Both the tea and the cake match P1 and P2.](figures/05-joins-trace.svg)

The cake earns 12 points. The tea earns 8. Correct the rewards balance. Refunding $10 would give Mina her lunch for free.

</details>
</details>

**[Try the fix on two sandwiches that cost the same →](chapters/05-joins.md#two-sandwiches-at-the-same-price)**

## Read the book

[Start at chapter 1](chapters/01-grain.md) · [Detailed contents](CONTENTS.md) · [Answers](ANSWERS.md)

### I　Modeling sales, payments and history

1. [Fact tables and grain](chapters/01-grain.md)
2. [Allocating cash to recordings](chapters/02-cash.md)
3. [Run-length encoding](chapters/03-video.md)
4. [Slowly changing dimensions](chapters/04-history.md)
5. [Joining orders and payments](chapters/05-joins.md)

### II　Running data pipelines

6. [Event time and processing time](chapters/06-time.md)
7. [Idempotent pipelines](chapters/07-replay.md)
8. [Backfills and dependencies](chapters/08-backfills.md)
9. [Partitioning and data skew](chapters/09-partitions.md)
10. [Query cost and pruning](chapters/10-cost.md)

### III　Extracting, searching and checking data

11. [Document layout and OCR](chapters/11-layout.md)
12. [Matching supplier records](chapters/12-entities.md)
13. [Search results and inventory counts](chapters/13-inventory.md)
14. [Precision and recall](chapters/14-evaluation.md)

### IV　Reviewing changes and measuring results

15. [Reviewing a coding agent’s changes](chapters/15-permissions.md)
16. [Reading a distributed trace](chapters/16-traces.md)
17. [Write, audit, publish](chapters/17-release.md)
18. [Measuring return visits](chapters/18-feedback.md)

## Take the picture test offline

[Download the ZIP](https://github.com/ChaiWithJai/vidya-illustrated/archive/refs/heads/main.zip), extract it and open **reader.html** in a browser. Choose **Picture test** to predict the next step before seeing the explanation. The reader also includes the café and video experiments. Your notes stay in your browser unless you export them.

[Course references](SOURCES.md) · [Maintaining the book](docs/README.md)
