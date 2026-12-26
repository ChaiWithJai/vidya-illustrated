# Can the reader explain the next picture?

Open the downloaded reader and choose **Picture test**. Try one unfamiliar chapter before reading the prose. Say which mark you followed and what you think will happen next. If the drawing leaves out evidence, choose “I’m stuck” and name the missing clue.

The reader saves responses locally when browser storage is available. Export the JSON to keep it. No responses are uploaded. For a fresh session, use a separate browser profile.

## What changed

In [the earlier edition](https://github.com/ChaiWithJai/vidya-illustrated/tree/0b63334219ba101066b53b76fc68fa8ea2a3109f), 42 of the 74 chapter illustrations used the same three-column layout. A receipt, a time interval and a software release all looked alike. The new edition replaces those 42 images, redraws the cash split and adds a fourth-book variation. It retains the video sequence.

In [Grokking Algorithms, first edition](https://www.manning.com/books/grokking-algorithms), printed page 44 lets a reader watch a caller stay in place while another call leaves. On page 166, a growing grid preserves earlier decisions. The useful test for our pages is whether a reader can point to what stayed fixed and what moved.

## Editorial observations before reader testing

| Chapter | Earlier risk | Picture test |
|---|---|---|
| [1](../chapters/01-grain.md) | The receipt used to repeat titles without drawing copies. | The customer buys one more Atlas. The clerk changes the quantity on line 1. How many books and lines now? |
| [2](../chapters/02-cash.md) | The old split never showed how the bank total could double. | The draft lists $64. How many times did each $8 piece leave the bank? Give A three quarters of the deposit. What remains for B? |
| [3](../chapters/03-video.md) | The original sequence works. Test whether the reader separates identity from adjacency. | The playhead goes from frame 9 to 10. Is the next picture new? Is it the start of a new visit? |
| [4](../chapters/04-history.md) | The old table gave away the endpoint decision. | A support ticket arrives at the start of day 8. What plan owns it if a change takes effect immediately? |
| [5](../chapters/05-joins.md) | The join result was visible without the matching action. | Add the $6 cake to order 9. Keep both payments. How many times does the export credit the cake? How much does it add? |
| [6](../chapters/06-time.md) | A date table hid the distinction between the two clocks. | The sale report uses the sale time. The arrival report uses the warehouse time. How many records does July 1 gain in each report? |
| [7](../chapters/07-replay.md) | Rows made two suppliers look interchangeable. | Each supplier numbers its own bills. What amount would go unpaid if the clerk paid only the first invoice numbered 7? |
| [8](../chapters/08-backfills.md) | A readiness label hid the dependency between days. | Wednesday’s trades add $15. Can you publish that change? Can you publish the closing balance without Tuesday’s close? |
| [9](../chapters/09-partitions.md) | A single total concealed the operation required to reduce the largest task. | One customer owns 900 million rows. Would doubling the worker count cut the largest task in half if each customer must stay together? |
| [10](../chapters/10-cost.md) | A candidate block looked like a guaranteed hit. | If all you know is a minimum of 1 and a maximum of 4, can you guarantee that day 2 occurs? Invent a block without it. |
| [11](../chapters/11-layout.md) | An abstract scale calculation hid the wrong field. | The original total occupies (700, 1600) to (900, 1660). If the preview halves the page dimensions, where do its two corners land? |
| [12](../chapters/12-entities.md) | The list of candidate counts skipped elimination. | The registry lists V17 in Portland and V42 in York. Which candidate can you rule out for document 2? What about document 1? |
| [13](../chapters/13-inventory.md) | A displayed total erased the competing histories. | Yesterday there were also three FAQs. Does the missing row prove ingestion failed? What count separates a failed load from FAQs with no lesson? |
| [14](../chapters/14-evaluation.md) | A ratio hid which records entered the denominator. | An alert needs a score of at least 80. Which alert wastes a review? Which real matches never reach the queue? |
| [15](../chapters/15-permissions.md) | A verdict gave no opportunity to inspect the offending path. | Only tests/inventory.py is authorized. Which path remains after subtracting the approved files from the diff? |
| [16](../chapters/16-traces.md) | The combined duration can be mistaken for elapsed time. | Which milliseconds did the two services both count? What part of the parent request is still unexplained? |
| [17](../chapters/17-release.md) | The audit badge had no physical anchor. | Revision 42 arrives after the audit. What moves with the new file, and what stays attached to 41? |
| [18](../chapters/18-feedback.md) | The earlier table separated age from the return event. | Only pairs at least 30 days old enter the report. A dot marks a jump, which counts as a return only on days 1 to 30. Which pairs enter the denominator? Which return counts? |

## Running another pass

1. Record a first prediction without hints. Ask the reader to point to the clue. A correct guess with no supporting mark is weak evidence.
2. Reveal the next picture. Keep the original prediction. Ask which part of the drawing changed their mind.
3. Check the chapter exercise using a different input. For the café, ask about the soup and three payments. A reader who learned the rule can explain all three matches.
4. Group exported responses by chapter. Separate missing evidence, misleading marks, answer leakage and wrong reasoning. Preserve the reader’s wording. Redraw one step and repeat with someone who has not seen the answer.

No human outcomes are reported here. Automated checks cover navigation, hidden answers, rendering and exercise outputs. They cannot establish that a reader learned the idea.
