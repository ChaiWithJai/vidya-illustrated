# Maintaining the book

[Read the book](../README.md) · [Contents](../CONTENTS.md) · [Course references](../SOURCES.md)

The 18 numbered entries in `CONTENTS.md` define the order of the book. Keep the chapter titles, section links and answer anchors in sync. Three older Markdown files preserve links to the renamed lessons.

## Edit a case

1. Edit its Markdown under `chapters/` and the SVGs under `figures/`. Keep the figure descriptions meaningful without color.
2. If the query changes, check the result by hand and update `tools/expected.json`. The check runs the first SQL block of each chapter in a separate in-memory SQLite database.
3. Check the one-based before and after figure positions in `tools/reader/picture_tests.json`. The first picture must contain enough evidence to answer the question. The second should show the step a learner might miss.
4. Update `ANSWERS.md` and the relevant entry in `CONTENTS.md`. Rebuild the offline edition and commit `reader.html` with the source changes.

## Rebuild and verify

Use Python 3 with markdown-it-py and Node.js 24. Run these commands from the repository root in a Python environment of your choice.

```sh
python3 -m pip install markdown-it-py==4.3.0
python3 tools/build_reader.py
node tools/check.mjs
```

Open `reader.html` offline. Try the prediction and “I’m stuck” paths, check the answer, and follow the next chapter link. Open the two experiments from the chapter menu. The reader embeds their source from `tools/reader/`.

## Review the teaching

[Illustration guidelines](ILLUSTRATING.md) · [Picture review](VISUAL_REVIEW.md) · [Reference comparison](BENCHMARK.md)
