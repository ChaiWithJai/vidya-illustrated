[Book](../README.md) · [Contents](../CONTENTS.md) · [Offline edition](../README.md#take-the-picture-test-offline)

# 11　Document layout and OCR

## The right number in the wrong place

An expense reviewer clicks “Show me the total.” The preview highlights the subtotal. The product team points out that the extracted amount is correct. Would you let the next hundred receipts through?

Look at the two receipts. The extractor always takes the first amount that looks like a total.

![Subtotal is highlighted twice. It equals Monday’s total but misses Tuesday’s tax.](../figures/11-layout-1.svg)

Monday’s receipt hides the mistake. Tuesday’s costs the employee 96 cents. A test that checks only Monday’s answer rewards the wrong behavior.

## Finding the second occurrence

Optical character recognition, or OCR, can give you text and a rectangle around each occurrence. Keep the page number with the rectangle. The same coordinates can appear on every page.

Start at the top left of page 2. Move right to increase x and down to increase y. The page measures 1,000 by 2,000 pixels. The two corners of the total are (700, 1600) and (900, 1660).

![A receipt page and a half-size copy with the same total field marked at 70% across and 80% down.](../figures/11-layout-2.svg)

The total sits well down the page. A box close to the top is suspect even before you read the number. Store the original page dimensions too. Without them, you can’t tell how far down 1,600 pixels should be.

## Shrinking the preview

The reviewer’s preview is 500 pixels wide and 1,000 high. Both dimensions halved. If you halve only the width of the box, its starting corner still lands outside the preview.

![A 200 by 60 pixel crop shrinks to 100 by 30. The two corners halve in both axes.](../figures/11-layout-3.svg)

## Checking the corners

```sql
WITH box(x1,y1,x2,y2) AS (VALUES (700,1600,900,1660))
SELECT x1/2, y1/2, x2/2, y2/2 FROM box;
```

The resulting box is 100 pixels wide and 30 high. In this example every coordinate divides evenly. For fractional results, keep the precision until you draw the box.

Verify that the highlighted amount belongs to the Total label. Then try Tuesday’s receipt. An amount check and a location check catch different errors.

## Exercise

The preview adds a margin of 20 pixels on the left. Which coordinates change?

---

[← Previous chapter](10-cost.md) · [Check your answer](../ANSWERS.md#answer-11)　 ·　 [Next → Matching supplier records](12-entities.md)
