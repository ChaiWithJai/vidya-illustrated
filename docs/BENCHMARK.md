# Editorial benchmark

The comparison uses the first edition of [Grokking Algorithms](https://www.manning.com/books/grokking-algorithms) by Aditya Bhargava. We inspected the contents (printed vii–xi) and each opening in the supplied PDF. Stories belong under technical headings. A reader looking for a technique should find it without knowing the plot.

| Chapter | Printed start | Pages until next opening or answers | Approximate extracted word tokens |
|---:|---:|---:|---:|
| 1 | 1 | 20 | 4,150 |
| 2 | 21 | 16 | 3,198 |
| 3 | 37 | 14 | 1,897 |
| 4 | 51 | 22 | 3,660 |
| 5 | 73 | 22 | 4,401 |
| 6 | 95 | 20 | 3,141 |
| 7 | 115 | 26 | 3,590 |
| 8 | 141 | 20 | 3,484 |
| 9 | 161 | 26 | 4,129 |
| 10 | 187 | 16 | 2,448 |
| 11 | 203 | 18 | 3,913 |

Printed page 1 corresponds to PDF page 20. Counts use pdftotext layout output, splitting on page breaks and counting word tokens. Running heads, code and blank pages can affect counts. Median span is 20 pages. Median extracted count is 3,590. Our Markdown has no fixed pagination. Do not equate length with comprehension.

The first Vidya edition had five files totaling 1,280 whitespace-separated words including Markdown. Chapter 3 was 232. The expanded chapter uses fifteen figures and covers the same sequence from three different grains. Run the checks for current chapter lengths.

## Current edition

The reference PDF has 479 embedded image placements across printed pages 1–220, including recurring chapter portraits. The numbers below count illustrations used in each chapter. A figure can contain several panels. Neither count measures comprehension.

| Chapter | Figures |
|---|---:|
| [Fact tables and grain](../chapters/01-grain.md) | 4 |
| [Allocating cash to recordings](../chapters/02-cash.md) | 3 |
| [Run-length encoding](../chapters/03-video.md) | 15 |
| [Slowly changing dimensions](../chapters/04-history.md) | 3 |
| [Joining orders and payments](../chapters/05-joins.md) | 5 |
| [Event time and processing time](../chapters/06-time.md) | 3 |
| [Idempotent pipelines](../chapters/07-replay.md) | 4 |
| [Backfills and dependencies](../chapters/08-backfills.md) | 4 |
| [Partitioning and data skew](../chapters/09-partitions.md) | 3 |
| [Query cost and pruning](../chapters/10-cost.md) | 3 |
| [Document layout and OCR](../chapters/11-layout.md) | 3 |
| [Matching supplier records](../chapters/12-entities.md) | 3 |
| [Search results and inventory counts](../chapters/13-inventory.md) | 5 |
| [Precision and recall](../chapters/14-evaluation.md) | 4 |
| [Reviewing a coding agent’s changes](../chapters/15-permissions.md) | 3 |
| [Reading a distributed trace](../chapters/16-traces.md) | 3 |
| [Write, audit, publish](../chapters/17-release.md) | 4 |
| [Measuring return visits](../chapters/18-feedback.md) | 3 |

A useful reader test is to stop before the query and predict the next row. Then change one assumption. Ask the reader to point to the first part of the picture that changes and explain why.
