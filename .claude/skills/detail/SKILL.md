---
name: detail
description: Optional second step for an existing model - give it a textured surface (basket weave, knit, bark) or a sculpted, realistic body in Blender, while everything that must fit stays exact. Use when the user asks for a nicer, realistic, organic or decorative look, and on your own decision after `design` or `tweak` when looks are part of the job (planter, vase, lamp, figure, animal, bank, ornament, gift).
argument-hint: <model-name> <look, e.g. "bark" or "a realistic pig">
---
Give this part a detailed look: $ARGUMENTS

`model.py` stays the source of all function and is not changed. A recipe next to it, `detail.py`, says what Blender may change.
Result: `out/<name>-<look>.3mf` beside the plain print file. It is a mesh: no STEP, and later size changes go into `model.py`.

1. **Decide: is it worth it?** Your call, no need to ask. Do not announce it as an extra; say in one line why you did it.
   - Yes: people look at it, and the plain shape misses what it should be: an animal or figure made of boxes, a planter, vase, lamp or
     gift with a bare wall. The plain part is ready to print, or only sizes or loads that do not touch the look are open.
   - No: brackets, mounts, jigs, tools, gauges, inserts, parts behind furniture; a mating or load-bearing surface is all there is;
     the user wants it plain, small, cheap or fast; a fit gauge has to come first. Then do not mention it.
   - In doubt → no. One look, the one that suits the part; more only if the user asks to choose.
   - The plain version stays, and the user hears both times. More than 50% extra print time → recommend the plain one or a calmer texture.
   - Plain part does not work (`./cad check` FAIL, failed probe) → `/tweak` first.
2. **Pick the mode.**
   - `wall`, texture on an outer wall: cheap, repeatable. Round, polygonal or (rounded) rectangular walls, straight or conical.
   - `sculpt`, a new body around the working parts: for figures. Takes several rounds; tell the user so.
3. **Name what must survive before you draw.** Every thread, bore, slot, seat, recess, mating face and flat base.
   - `wall`: all outside the band `z=(low, high)` is protected by itself. Keep the band off rims, joints and faces that touch
     something; the texture adds up to 2.5 mm, so check the play to the mating part. An opening inside the band → its solid in `cut`.
   - `sculpt`: working solids go in `add`, openings in `cut`, built from the parameters of `m` (the loaded model.py). Cut happens
     first, then add. Without them the `keep` check FAILs.
   - Paths and holes the user needs: META probes of the model run again on the result; add more with `PROBES = [...]`.
4. **Write `detail.py`.** Start from the matching example, the only other models to read here:
   `models/garden/plant-pot/detail.py` (wall) or `models/money/piggy-bank/detail.py` (sculpt). Contract: docstring of
   `cadstudio/detail.py`; shapes for `sculpt(k)`: `ellipsoid`, `limb`, `tube`, joined with `k.blend(a, b, soft)`, cut with
   `k.carve(a, b)`, `pair=True` = left and right. Own texture: `def texture_<look>(u, z, p, length)` in `detail.py`.
   - Details ≥ 0.8 mm wide, 0.6-2.5 mm deep: finer ones vanish in a 0.4 mm nozzle.
   - Undersides at 45 deg: `k.stand(body, up_to=z)` near the bed, `k.hollow(body, wall=2.6)` inside. Protruding parts (ears, tails)
     lean on the body or rise steeply. Carve into the surface after `stand`; carve before `hollow`, so a wall stays behind it.
   - No known characters, brands or copies of someone's design: make an original one.
5. **Iterate** `./cad detail <name> --look <look> --no-slice` (max 5; 1-2 minutes each, small draft picture). Read `keep`, `holes`, `probe`, `walls` as
   function: a FAIL there is fixed in the recipe, never by loosening `add`/`cut`. `holes` = a detail broke through a wall; a ring you
   add on purpose → `loops=1`. Look at `out/detail.png` (plain left, detailed right) ONCE per round for `sculpt`, once for `wall`.
6. **Deliver.** Full `./cad detail <name> --look <look>`, send `out/detail.png`. Say: time and grams against the plain version, what
   stayed exact, supports, and that a print shows layer lines the picture does not. The user picks; commit `detail.py` with only the
   chosen look's files (`<name>-<look>.3mf`, `detail-<look>.md`, `.json`, `detail.png`), as in the CLAUDE.md workflow.

After a change of `model.py`, `./cad check` warns that the detailed file is outdated → run `./cad detail` again.
