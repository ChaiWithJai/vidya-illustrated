# The Illustrated Analytics Engineer

*How data becomes information, how information gets lost, and how to build systems you can check.*

Two recordings can show the same three pictures in different orders. If all you saved was a list of pictures, could you tell which recording a student watched?

**[Start with run-length encoding](chapters/03-video.md)** · [Detailed contents](CONTENTS.md) · [Answers to exercises](ANSWERS.md)

![The same three images can describe two different histories.](figures/video-04.svg)

This working edition contains one full chapter and seventeen short worked lessons. Each includes a runnable SQL example. The cases use small synthetic datasets so you can trace the result on paper.

# Contents

## I　Representing the world

1. [Fact tables and grain](chapters/01-grain.md)
2. [Many-to-many relationships](chapters/02-cash.md)
3. [Run-length encoding](chapters/03-video.md)
4. [Slowly changing dimensions](chapters/04-history.md)
5. [Join cardinality](chapters/05-joins.md)

## II　Moving information

6. [Event time and processing time](chapters/06-time.md)
7. [Idempotent pipelines](chapters/07-replay.md)
8. [Backfills and dependencies](chapters/08-backfills.md)
9. [Partitioning and data skew](chapters/09-partitions.md)
10. [Query cost and pruning](chapters/10-cost.md)

## III　Document processing and evaluation

11. [Document layout and OCR](chapters/11-layout.md)
12. [Entity resolution](chapters/12-entities.md)
13. [Retrieval and aggregation](chapters/13-inventory.md)
14. [Precision and recall](chapters/14-evaluation.md)

## IV　Agent orchestration and verification

15. [Agent permissions](chapters/15-permissions.md)
16. [Distributed tracing](chapters/16-traces.md)
17. [Write-audit-publish](chapters/17-release.md)
18. [Feedback and evaluation bias](chapters/18-feedback.md)

## Running the experiments

Download or clone this repository. Open [experiment.html](experiment.html) locally to change a frame sequence and inspect the reconstruction. GitHub shows the source when you click an HTML file.

Run `node check.mjs` with Node.js 24 to execute the SQL printed in the book against in-memory SQLite databases and check the local links. No credentials or package installation required.

[Course references](SOURCES.md) · [Illustration notes](ILLUSTRATING.md) · [Editorial benchmark](BENCHMARK.md)
