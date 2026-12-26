[Vidya Illustrated](../README.md)　 /　 3 of 5

# Did the editor blink?

Pip saves only one picture for each timestamp on the player. On replay, the cursor jumps. An entire selection has vanished.

**Can two different screen changes wear the same clock label?**

![12.0416 and 12.0424 seconds both display as 12.042 seconds at millisecond precision.](../images/video.svg)

A video player rounds time to make it readable. A warehouse needs enough precision to tell the observations apart. Here one recording has one stream, with time measured in ten-thousandths of a second.

### Test your prediction

```sql
WITH runs(recording, stream, tick) AS (
  VALUES ('demo',1,120416), ('demo',1,120424)
), identities AS (
  SELECT DISTINCT recording, stream, tick FROM runs
)
SELECT COUNT(*) AS runs,
       COUNT(DISTINCT ROUND(tick / 10.0)) AS clock_labels
FROM identities;
```

Two distinct starts share one display label. Keep the recording, stream and original start tick together as the key. Derive milliseconds afterward. This preserves event identity. It does not tell you how similar the pixels are.

### Try alone

Add another stream that starts at tick 120416. Then replay that row twice.

<details>
<summary>Compare your reasoning</summary>

The new stream adds one identity. Replaying its row adds none. You should see three runs and one label. If you compress frames, keep a mapping from every run to its stored image so playback can recover the sequence.

</details>

[Source notes](../SOURCES.md) · [Next → The invoice that came back](04-invoice.md)
