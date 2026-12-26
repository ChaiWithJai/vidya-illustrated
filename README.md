# Vidya Illustrated
## Where did the rows go?

A small picture book about analytics engineering. Five mysteries, a pocketful of SQL, and a mouse who insists on counting everything twice.

<p align="center"><img src="images/cover.png" width="590" alt="A mouse inspects a ticket counter while an orange ticket escapes."></p>

**Start with [the missing FAQs](chapters/01-faq.md).** Guess the answer before you scroll. Every chapter has a drawing, a tiny dataset, a runnable query and a twist.

| Mystery | What you’ll learn | Take it further |
|---|---|---|
| [01 · Where did the FAQs go?](chapters/01-faq.md) | Filters and missing groups | Reconcile a semantic metric |
| [02 · Who got paid in June?](chapters/02-cash.md) | Fact grain and allocation | Practice a modeling interview |
| [03 · Did the editor blink?](chapters/03-video.md) | Identity and rounding | Design a replay check |
| [04 · The invoice that came back](chapters/04-invoice.md) | Composite keys and idempotency | Specify a dbt test |
| [05 · Is Tuesday ready?](chapters/05-airflow.md) | Freshness and dependencies | Plan a safe backfill |

### Run all five experiments

With Node.js 24 installed, run `node check.mjs`. It extracts the SQL from the chapters and checks the answers in memory with SQLite. No account, packages or warehouse required. The examples use synthetic data. They illustrate concepts without reproducing cloud infrastructure.

### Use this as a kata

Spend 25 minutes on one case. Give yourself three minutes to ask a clarifying question, seven to draw the rows, ten to change the query and five to solve the twist without hints. For a longer session, swap diagrams with a partner and ask them to break your assumptions.

[How to illustrate a chapter](ILLUSTRATING.md) · [Course notes and provenance](SOURCES.md) · [Vidya Library](https://chaiwithjai.com/vidya)
