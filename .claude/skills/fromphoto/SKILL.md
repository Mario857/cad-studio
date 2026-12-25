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
3. No scale reference, or a mating size with an error above ±0.5 mm (a gauge that wide is useless) → stop: reply in ≤ 6 lines
   with the ONE or TWO sizes everything follows from (usually the mating bore/width and the depth), where to put the
   calipers, and a one-line photo tip. Do not guess.
4. Any other UNVERIFIED mating size → fit gauge, its range covering the whole ±error (`/design` stage 2). It is delivered
   without waiting for an answer; ask for the result and the missing sizes in that same reply.
5. Nothing UNVERIFIED that mates, or the sizes are confirmed → `/design` from stage 1, with the notes from step 2 as the brief.
