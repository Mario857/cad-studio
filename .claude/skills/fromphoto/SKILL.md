---
name: fromphoto
description: Design a part from a photo, screenshot or hand sketch; sizes read off the image stay UNVERIFIED until measured. Use whenever the input for a new part is an image, even without typing /fromphoto. Not for a photo of a finished print; use printed.
argument-hint: <image path> [reference object + its real size, e.g. credit card 85.6 mm] [what to make]
---
Design from image: $ARGUMENTS

1. Read `docs/lessons.md` and `docs/photo-guide.md`. A path → open it ONCE with Read (images cost tokens);
   attached in chat → use it directly.
2. Write down, before any CAD:
   - what the object is, what it must do, and which features mate with something;
   - the scale reference (named object in the frame with its known size, or "none") and whether it lies in the same
     plane as the feature. If it is nearer or further from the camera, scale does not transfer: treat it as "none";
   - each dimension as `value ±error`. `MEASURED` only if the number is written in the image, `STANDARD` if it is a
     named standard part (M4, 608, `./cad objects`), otherwise `UNVERIFIED`;
   - what the photo cannot show (back face, depth, wall thickness) as an explicit assumption. Never invent it silently.
3. Several unknowns → ask for the ONE or TWO that everything else follows from (usually the mating bore/width and the depth).
4. Any UNVERIFIED mating dimension → fit gauge/coupon FIRST, its range covering the whole ±error
   (`/design` stage 2; error above ±0.5 mm → ask for a caliper reading first, a gauge that wide is useless), then stop and ask the user to measure/test. Never design the final part from photo sizes alone.
   Once the sizes are confirmed, continue with `/design` from stage 3.
5. No scale reference → do not guess sizes: reply with the list of dimensions to measure (calipers) and a
   one-line photo tip. At most 6 lines.
