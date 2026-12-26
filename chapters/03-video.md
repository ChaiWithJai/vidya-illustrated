[Book](../README.md) · [Contents](../CONTENTS.md) · [Offline edition](../README.md#take-the-picture-test-offline)

# 3　Run-length encoding

## Finding the moment a filter changed

“I copied the query exactly. Why did my result change?” A student remembers the instructor reversing a filter halfway through the lesson. She wants to replay the second when the sign flipped. You have a recording, a transcript and a storage bill. Which parts of the video can you throw away?

By the end of this chapter you’ll be able to encode repeated observations, recover a screen at a given time and calculate when the extra bookkeeping costs more than it saves. Along the way we’ll use a trick from the course’s sports data lab. Finding a player’s streak of active seasons turns out to be the same problem as finding an uninterrupted stretch of identical screens.

### Three different pictures

Watch the editor. The instructor opens a query, adds a condition, then reverses the sign. Give each distinct picture a letter. We’ll use those letters as shorthand for the entire image, down to the last pixel.

![A shows the original query. B adds a greater-than filter. C reverses the sign.](../figures/video-01.svg)

For our first experiment the recorder takes a picture at regular intervals. Each frame shows exactly one of these three states. We care about reconstructing the sampled frames. A change that begins and ends between samples is already beyond our reach.

### The cost of a second

A raw RGB picture has three color values at each pixel. Suppose each value uses one byte. Work out the cost of a single frame before multiplying by the frame rate.

![An enlarged pixel has red, green and blue channels of eight bits each.](../figures/video-02.svg)

At 1,920 by 1,080 pixels that’s 6,220,800 bytes. At 30 frames a second, one second costs 186,624,000 bytes. An hour takes 671,846,400,000 bytes, about 672 GB in decimal units. Ten thousand hours come to about 6.72 PB.

These are raw samples. An actual video file normally uses a codec that exploits redundancy within and between frames. Our problem is narrower. Imagine building a searchable collection of screenshots alongside the original recording. Which frames should our index retain, and what should point to them?

### Three answers to one question

Take a pencil and mark each point where the editor changes. Count the first picture as the beginning of a visit. Cover the next section until you have three answers.

![Twelve frames in order, AAAABBBCCAAA.](../figures/video-03.svg)

The recorder observed twelve frames. The image store needs three pictures. The instructor visited four screen states in sequence because A appears twice, separated by B and C. Someone asking “How many screens?” might want any of the three.

## Distinct values and lost order

Try the simplest possible optimization. Build a set of the images you saw. Store A, B and C once apiece. You’ve reduced the number of stored pictures by 75%. Can the student now jump to the moment the instructor reversed the filter?

![A long hold on A and a rapid cycle through ABC both map to the same set of pictures.](../figures/video-04.svg)

Give the set to a friend who has never seen the input. Ask which of these timelines it describes. There’s no evidence left to settle the argument. Even adding a frequency to each picture leaves a problem. AAB and ABA have identical frequencies and different endings.

This is an impossibility proof you can draw. Find two inputs that require different answers but produce the same stored representation. A reader of that representation gets exactly the same information in both cases. At least one answer must be wrong.

The trick is useful in warehouse design. If your proposed daily summary stores only dollars and transaction counts, draw two days with the same totals and different numbers of customers. Can it ever answer a distinct-customer question accurately for arbitrary inputs?

## Detecting run boundaries

A **run** is a maximal uninterrupted stretch of equal values. Maximal means you cannot extend the stretch one step to either side without leaving the sequence or changing the value. Splitting AAAA into AA and AA preserves the pictures, but it creates an unnecessary boundary.

### Look one position back

Start at the left. The first frame always starts a run. At each later position, cover everything except this frame and its immediate predecessor. If they differ, write 1. Otherwise write 0.

![The boundary flags are 100010010100.](../figures/video-05.svg)

Notice the 1 under frame ten. A has appeared before. That fact is irrelevant to this decision. Only the change from C to A matters.

### Add as you walk

Keep a running count of the ones. Inside a run the count stays still. The moment a different picture appears, the count increases by one. That gives every visit a number without comparing it with any distant frame.

![Adding the boundary flags gives run numbers 111122233444.](../figures/video-06.svg)

At position eight, three runs have begun. At position nine the answer remains three. The fourth run starts at ten. If you grouped by image alone you would fuse runs one and four. Grouping by the running count keeps them separate.

### Implementing the encoder

Here is the entire transformation in SQLite. The frame numbers are consecutive positive integers and the image labels are present. Change a single letter in the input and predict which boundaries move.

```sql
WITH frames(i, image) AS (
  VALUES (1,'A'),(2,'A'),(3,'A'),(4,'A'),(5,'B'),(6,'B'),
         (7,'B'),(8,'C'),(9,'C'),(10,'A'),(11,'A'),(12,'A')
), flags AS (
  SELECT i, image,
    CASE WHEN image = LAG(image) OVER (ORDER BY i)
         THEN 0 ELSE 1 END AS starts
  FROM frames
), numbered AS (
  SELECT i, image,
    SUM(starts) OVER (ORDER BY i ROWS UNBOUNDED PRECEDING) AS visit
  FROM flags
)
SELECT visit, image, MIN(i) AS start_frame, MAX(i)+1 AS stop_frame
FROM numbered GROUP BY visit, image ORDER BY visit;
```

| Visit | Picture | Start | Stop | Length |
|---:|:---:|---:|---:|---:|
| 1 | A | 1 | 5 | 4 |
| 2 | B | 5 | 8 | 3 |
| 3 | C | 8 | 10 | 2 |
| 4 | A | 10 | 13 | 3 |

Read the query backward to debug it. A visit with the wrong length means its frame membership is wrong. Inspect numbered. If a number rises when the picture stays constant, inspect flags. If the first frame of one video inherits the last picture of another, the window is comparing unrelated observations.

For several videos, keep recording and stream identifiers throughout. Partition both windows by those identifiers and include them in the final grouping. Establish a unique order within each stream first. A tie with conflicting payloads is an upstream question about identity. Picking whichever row the engine happens to read first makes the error difficult to reproduce.

## Half-open intervals

Where is frame five? Write the last frame of A and the first frame of B on paper. Then draw a cut between them. We name each cut using the frame immediately to its right.

![A occupies the interval from one up to five. B begins at five.](../figures/video-07.svg)

The first interval is written **[1, 5)**. The square bracket includes one. The parenthesis excludes five. Frame five belongs to B alone. The last interval stops at 13 even though there is no thirteenth picture. That final cut sits just past the sequence.

This convention buys two conveniences. Subtract start from stop to get a duration in frames. Compare the stop of one run with the start of the next to test whether they meet. There’s no extra plus one hiding in either rule.

## A dictionary of images

Four visits still mention A twice. Separate the description of an occurrence from the bytes it displays. Assign a stable image identifier to each exact picture. Store its bytes once and place the identifier in each visit.

![Four run records point to three pictures. Both the first and fourth point to A.](../figures/video-08.svg)

Follow the lower arrow backward. If the student asks for the last appearance of A, the answer lives in the timeline. If they ask how many bytes A occupies, inspect the image store. If an engineer deletes the first run and immediately deletes its image, what happens to the last run?

A safe cleanup checks whether any remaining reference still needs the asset. This includes references in other recordings if the dictionary is shared. Counting references and counting occurrences become related maintenance tasks.

### Seeking to a frame

The learner drags the playhead to frame eleven. Suppose the starts are sorted. Find the greatest start no larger than eleven. The candidate starts at ten. Before looking up its image, check that eleven is below the stop.

![The playhead falls in the final visit to A.](../figures/video-09.svg)

A sequential scan can inspect all R runs. With a sorted array of starts you can halve the remaining candidates at every comparison. For 1,024 possible runs, ten halvings leave one candidate. A database can use an appropriate index to avoid a full scan, but the SQL alone does not guarantee a particular physical plan.

For continuous playback the situation is different. Remember your current run. Keep displaying its picture until the stop, then move forward one record. A viewer scrubbing back and forth and a viewer watching straight through reward different access patterns.

### Why a row count can lie

An engineer checks that all lengths add to twelve and declares victory. Move the first stop from five to four. Then move the second stop from eight to nine. What happened to the sum?

![A gap leaves a frame with no owner. An overlap gives another frame two owners.](../figures/video-10.svg)

The sum is still twelve. Frame four has no owner. Frame eight has two. Check the first boundary, the last boundary, positive lengths and every adjacent pair. In this example you should also check that neighboring runs have different image identifiers. That last rule establishes maximality, a separate property from coverage.

## Storage and running time

Let N count frames, R count runs and U count distinct pictures. For a nonempty sequence, every picture occurs in at least one run and every run contains at least one frame. So 1 ≤ U ≤ R ≤ N.

Suppose a picture costs B bytes and a run record costs M bytes, including its reference. Ignore file headers and dictionary indexes for a first estimate.

- Storing every frame costs **N × B**.
- Storing images and runs costs **U × B + R × M**.
- The dictionary wins when **(N − U) × B > R × M**.

The left side counts image bytes saved. The right side counts the price of remembering history. For our twelve frames, if a picture costs 100 bytes and a run costs 10, we spend 340 instead of 1,200. That saves about 71.7%. The count of distinct images alone suggested 75%.

![Storage for 1,000 frames with run records one tenth of an image. Lecture costs 9 image units, typing 200 and motion 1,100.](../figures/video-11.svg)

The chart uses hypothetical pairs of (unique pictures, runs) of (8, 10), (180, 200) and (1,000, 1,000). The vertical line is the cost of storing all frames. With no repetition you spend an extra 10% on metadata. A blinking cursor presents a different surprise. Alternating ABAB can make R as large as N even when U is just two.

A streaming run detector needs one previous label and a counter. With ordered labels, it makes N − 1 neighbor comparisons and uses constant working space aside from output. Building an image dictionary is additional work. Reading every pixel of every raw frame costs time proportional to N × B. Sorting unordered events may dominate the window query. Always ask which work a performance claim includes.

## Lossy equality

A colleague suggests treating two screens as equal whenever fewer than 1% of pixels differ. Look at the screens below. Which one includes an order whose x value is 2?

![Changing a single comparison sign reverses the filter.](../figures/video-12.svg)

A tiny visual difference can change the entire answer. Decide which errors matter to the learner before selecting a threshold. For a coding tutorial, include examples with changed operators, decimal points and indentation. Also include harmless changes such as a blink in a cursor. Label important changes independently of the detector.

There’s another trap. Imagine a brightness threshold of five units and three successive values 10, 14 and 18. Each neighbor pair passes. The endpoints differ by eight. Comparing every sample with its predecessor can let the displayed representative drift. Comparing against the current run’s first sample bounds that particular drift, although it cannot protect the meaning of a code edit.

## Time and identity

### Variable sample spacing

Our first diagram quietly assumed that frame numbers measure time. Take three observations at 0, 40 and 240 milliseconds. Each appears once.

![A is visible for 40 milliseconds and B for 200 under a hold-until-next-sample convention.](../figures/video-13.svg)

Under a hold-until-next-sample rule, B lasts five times as long as A. The third duration remains unknown until we learn the end of the recording or another timestamp. A count of observations cannot answer a duration question here.

### A display clock as a key

The following synthetic collision illustrates the identity rule in the [reviewed Vidya peer model](../SOURCES.md). Consider two screen starts measured in ticks of one ten-thousandth of a second. Ticks 120416 and 120424 are distinct. Divide by ten and round to display milliseconds.

![Both exact ticks become 12.042 seconds on the player.](../figures/video-14.svg)

A primary key built from the rounded clock loses a start. Preserve recording, stream and exact starting presentation timestamp under the peer model’s uniqueness assumption. Attach the display label after identifying the run. If the source can reset its clock within a stream, you must investigate whether a segment or epoch is also required.

This is the same two-input proof we used for DISTINCT. Distinct histories can share a display value. Moving the rounding step to the end keeps the ambiguity out of storage.

## Reconstruction tests

Draw twelve empty boxes. For each run, fill its interval with the referenced image. Compare every box with its original. A correct lossless encoder must satisfy **decode(encode(input)) = input**.

![The reconstructed twelve letters match the original sequence position by position.](../figures/video-15.svg)

Try one more test. Swap the pictures for the middle two runs without changing their boundaries. Their lengths still sum to twelve. Coverage is perfect. Every reference resolves. Only a comparison with the original catches that you have replayed the wrong lesson.

In the [offline reader](../README.md#take-the-picture-test-offline), choose **Frame experiment**. Change the sequence, scrub to a frame and adjust the metadata cost. The experiment also shows the first position lost by a distinct-only reconstruction.

## Exercises

1. Encode AABAA BBBCA, ignoring the space. Count observations, runs and pictures, then write the half-open intervals.
2. A screen alternates between two images for 100 frames. Each image costs 1,000 bytes. At what run-record size do you break even?
3. Someone drops frame six from the input. Why can the window query invent a frame? Decide whether to flag a gap or assume the previous state continued.
4. A customer moves through Free, Pro, Enterprise and Pro. What belongs in the dictionary and what belongs in the timeline?

## Recap

An observation, an uninterrupted visit and a reusable asset answer different questions. Keep a timeline whenever order or duration matters. Check the reconstructed sequence and the storage bill separately. In the next chapter the cursor becomes a customer and the same boundary detector builds a history of plan changes.

---

[← Previous chapter](02-cash.md) · [Check your answer](../ANSWERS.md#answer-3)　 ·　 [Next → Slowly changing dimensions](04-history.md)
