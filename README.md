# The Illustrated Analytics Engineer

A customer buys $10 of food and earns points for $20. The cashier reaches for the refund button. What would you check first?

![Mina’s receipt and rewards statement for the same order](figures/05-joins-1.svg)

Mina paid $3 with a gift card and $7 by debit. The rewards export looks for every payment with the same order number. Follow the tea.

![The tea finds both payments on order 9](figures/05-joins-2.svg)

How many times will the $6 cake earn points?

<details>
<summary>Follow the cake through the export</summary>

![Each receipt line meets both payments](figures/05-joins-trace.svg)

The cake earns 12 points. The tea earns 8. The register collected $10. Correct the points before reaching for the refund button.

</details>

**[Investigate the receipt](chapters/05-joins.md)** · [Read from the beginning](chapters/01-grain.md) · [Detailed contents](CONTENTS.md) · [Answers](ANSWERS.md)

**[Download the illustrated reader](https://github.com/ChaiWithJai/vidya-illustrated/raw/refs/heads/main/reader.html)** and open the saved file in a browser. Choose **Picture test** to try the 18 cases before reading the chapters. Record a prediction or choose “I’m stuck” to see the next picture. You can export your notes. The reader sends nothing.

Each case includes a small dataset, a SQLite query and a change you can reason through on paper. [How to review the pictures](VISUAL_REVIEW.md)

## Contents

### I　Representing the world

1. [Fact tables and grain](chapters/01-grain.md)
2. [Allocating cash to recordings](chapters/02-cash.md)
3. [Run-length encoding](chapters/03-video.md)
4. [Slowly changing dimensions](chapters/04-history.md)
5. [Joining orders and payments](chapters/05-joins.md)

### II　Moving information

6. [Event time and processing time](chapters/06-time.md)
7. [Idempotent pipelines](chapters/07-replay.md)
8. [Backfills and dependencies](chapters/08-backfills.md)
9. [Partitioning and data skew](chapters/09-partitions.md)
10. [Query cost and pruning](chapters/10-cost.md)

### III　Document processing and evaluation

11. [Document layout and OCR](chapters/11-layout.md)
12. [Matching supplier records](chapters/12-entities.md)
13. [Search results and inventory counts](chapters/13-inventory.md)
14. [Precision and recall](chapters/14-evaluation.md)

### IV　Agent orchestration and verification

15. [Reviewing a coding agent’s changes](chapters/15-permissions.md)
16. [Reading a distributed trace](chapters/16-traces.md)
17. [Write, audit, publish](chapters/17-release.md)
18. [Measuring return visits](chapters/18-feedback.md)

## Running the experiments

Download or clone this repository. Open [experiment.html](experiment.html) locally to change a frame sequence and inspect the reconstruction. GitHub shows the source when you click an HTML file.

Run `node check.mjs` with Node.js 24 to execute the SQL printed in the book against in-memory SQLite databases and check the local links. No credentials or package installation required.

[Course references](SOURCES.md) · [Illustration notes](ILLUSTRATING.md) · [Editorial benchmark](BENCHMARK.md)

## Rebuilding the reader

After editing a chapter, run `python3 build_reader.py` from the book directory with `markdown-it-py` installed. It embeds the illustrations, exercises and answers in `reader.html`. The course references still require a connection. You can also open [the receipt exercise](receipt.html) on its own.
