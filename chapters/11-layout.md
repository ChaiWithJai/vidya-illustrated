[Contents](../README.md)　 /　 [Detailed contents](../CONTENTS.md)

# 11　Document layout and OCR

## Bounding boxes

A receipt contains a subtotal and a total, both reading 12.00. One includes tax of zero. To audit an extraction you need to find the correct occurrence even when the strings are identical.

![Page 2 → Subtotal 12, Total 12 → Which box?](../figures/11-layout.svg)

Keep a page identifier and a coordinate convention. Here the origin is the top left of a 1,000 by 2,000 pixel page. The total begins at (700,1600). A preview renders at half size.

## Transforming coordinates

```sql
WITH box(x1,y1,x2,y2) AS (VALUES (700,1600,900,1660))
SELECT x1/2, y1/2, x2/2, y2/2 FROM box;
```

**Result**　(350,800) to (450,830)

## Recap

A highlight copied in raw pixels will miss. Scale both corners. If the preview crops or rotates the image, apply that transform as well. A correctly placed highlight establishes provenance, while the amount still needs independent verification.

## Exercise

The preview adds a margin of 20 pixels on the left. Which coordinates change?

---

[Check your answer](../ANSWERS.md#answer-11)　 ·　 [Next → Entity resolution](12-entities.md)
