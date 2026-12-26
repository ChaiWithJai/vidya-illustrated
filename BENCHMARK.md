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

For a chapter to count as developed, give the reader an input they can trace, a tempting mistake they can disprove, a worked implementation, a cost or correctness boundary, and a different problem for independent practice. The short lessons still need expansion. [Contents](CONTENTS.md)

## Measuring this edition

The same word-token rule applied to the raw chapter Markdown includes SQL, headings, image descriptions and link targets. It slightly favors Markdown over extracted PDF text. This is a scale check, not a reading-time estimate.

| Vidya topic | Tokens | Figures |
|---|---:|---:|
| [Fact tables and grain](chapters/01-grain.md) | 203 | 1 |
| [Many-to-many relationships](chapters/02-cash.md) | 241 | 1 |
| [Run-length encoding](chapters/03-video.md) | 2,651 | 15 |
| [Slowly changing dimensions](chapters/04-history.md) | 214 | 1 |
| [Join cardinality](chapters/05-joins.md) | 221 | 1 |
| [Event time and processing time](chapters/06-time.md) | 194 | 1 |
| [Idempotent pipelines](chapters/07-replay.md) | 230 | 1 |
| [Backfills and dependencies](chapters/08-backfills.md) | 227 | 1 |
| [Partitioning and data skew](chapters/09-partitions.md) | 193 | 1 |
| [Query cost and pruning](chapters/10-cost.md) | 226 | 1 |
| [Document layout and OCR](chapters/11-layout.md) | 194 | 1 |
| [Entity resolution](chapters/12-entities.md) | 217 | 1 |
| [Retrieval and aggregation](chapters/13-inventory.md) | 255 | 1 |
| [Precision and recall](chapters/14-evaluation.md) | 203 | 1 |
| [Agent permissions](chapters/15-permissions.md) | 178 | 1 |
| [Distributed tracing](chapters/16-traces.md) | 198 | 1 |
| [Write-audit-publish](chapters/17-release.md) | 178 | 1 |
| [Feedback and evaluation bias](chapters/18-feedback.md) | 193 | 1 |

Run-length encoding reaches about 74% of the reference median by this rough measure. The other topics are worked lessons. The most important gap is that each short lesson still uses a single diagram. A full chapter should let a reader watch the same objects move across several figures, change a rule and reconstruct the result.
