# Answers to exercises

<a id="answer-1"></a>

## 1　Fact tables and grain

Only quantity changes, from three to four. A separate new line would also change the line count.

[Return to chapter 1](chapters/01-grain.md)

<a id="answer-2"></a>

## 2　Allocating cash to recordings

SQLite truncates these integer divisions. The sum falls short by one cent. Under a largest-remainder rule, A has the larger fractional share, so A receives 2,401 and B receives 800. Agree on a tie rule too. This is an interview exercise, not a claim about Spotify’s accounts.

[Return to chapter 2](chapters/02-cash.md)

<a id="answer-3"></a>

## 3　Run-length encoding

1. Ten observations, six runs, three pictures. A [1,3), B [3,4), A [4,6), B [6,9), C [9,10), A [10,11).
2. 100,000 = 2,000 + 100M. At 980 bytes per record the two costs match.
3. Both 5 and 7 are B. A row-based LAG treats them as neighbors and the encoded interval covers 6. Check consecutive positions before encoding. Filling the gap requires an explicit hold policy.
4. Three plans belong to the catalog. Four dated memberships belong to history. Pro appears twice.

[Return to chapter 3](chapters/03-video.md)

<a id="answer-4"></a>

## 4　Slowly changing dimensions

The first Pro interval ends at six. Insert Enterprise for [6,8). The change on day eight remains intact.

[Return to chapter 4](chapters/04-history.md)

<a id="answer-5"></a>

## 5　Joining orders and payments

The soup meets all three payments. The old export credits $30. The register collected $10. Grant ten points. The payment records show no excess to refund.

[Return to chapter 5](chapters/05-joins.md)

<a id="answer-6"></a>

## 6　Event time and processing time

Record a late exception with its event day and trigger an explicit repair. Reconcile the repair against the source before closing the exception.

[Return to chapter 6](chapters/06-time.md)

<a id="answer-7"></a>

## 7　Idempotent pipelines

The SQL chooses the last arrival, giving $18. A newer arrival alone cannot prove that a correction was authorized. If revisions are allowed, use a source version. Otherwise surface the conflict for review.

[Return to chapter 7](chapters/07-replay.md)

<a id="answer-8"></a>

## 8　Backfills and dependencies

No. DISTINCT absorbs the repeated orders and the join excludes weather. Add Tuesday’s prices, rerun its checks, then rebuild any later balances that depended on it. The query assumes a load counts only after validation.

[Return to chapter 8](chapters/08-backfills.md)

<a id="answer-9"></a>

## 9　Partitioning and data skew

Only if a viewer cannot occur on multiple shards. Otherwise partition by viewer or merge representations of the sets before counting.

[Return to chapter 9](chapters/09-partitions.md)

<a id="answer-10"></a>

## 10　Query cost and pruning

At 30 MB saved per query, four queries break even. The fifth saves 30 MB net.

[Return to chapter 10](chapters/10-cost.md)

<a id="answer-11"></a>

## 11　Document layout and OCR

The x coordinates become 370 and 470. The y coordinates stay fixed.

[Return to chapter 11](chapters/11-layout.md)

<a id="answer-12"></a>

## 12　Matching supplier records

Use a left join from documents and COUNT(r.id). COUNT(*) includes the unmatched left row.

[Return to chapter 12](chapters/12-entities.md)

<a id="answer-13"></a>

## 13　Search results and inventory counts

F2 still exists in the global count of 15. The lesson rises to 13, including one FAQ. Replacing F3 with another F1 preserves both counts. Compare the IDs against the expected set and check uniqueness. The missing F3 and the repeated F1 reveal different parts of the error.

[Return to chapter 13](chapters/13-inventory.md)

<a id="answer-14"></a>

## 14　Precision and recall

E joins the queue. Four of the five alerts are correct, and the detector found four of the five real matches. Precision and recall are both 80%. Five alerts exceed the morning budget by one. Decide who handles the fifth before changing the cutoff.

[Return to chapter 14](chapters/14-evaluation.md)

<a id="answer-15"></a>

## 15　Reviewing a coding agent’s changes

Run the new test against a known broken fixture. It must fail there and pass after the fix. Scope and behavior require separate checks.

[Return to chapter 15](chapters/15-permissions.md)

<a id="answer-16"></a>

## 16　Reading a distributed trace

The two spans now cover 600 ms instead of 700. End-to-end savings depend on what the parent waited for.

[Return to chapter 16](chapters/16-traces.md)

<a id="answer-17"></a>

## 17　Write, audit, publish

The fingerprint differs. Reject the promotion, create an immutable revision and rerun checks against that revision.

[Return to chapter 17](chapters/17-release.md)

<a id="answer-18"></a>

## 18　Measuring return visits

The pending count rises by 100. The mature rate remains one third. Compare cohorts with the same observation window.

[Return to chapter 18](chapters/18-feedback.md)
