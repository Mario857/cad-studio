---
name: detail
description: Optional second step for an existing model - give it a textured surface (basket weave, knit, bark) or a sculpted, realistic body in Blender, while everything that must fit stays exact. Use when the user wants a part to look nicer, more detailed, realistic, organic or decorative. Never on your own initiative.
argument-hint: <model-name> <look, e.g. "bark" or "a realistic pig">
---
Give this part a detailed look: $ARGUMENTS

`model.py` stays the source of all function and is not changed. A recipe next to it, `detail.py`, says what Blender may change.
Result: `out/<name>-<look>.3mf` beside the plain print file. It is a mesh: no STEP, and later size changes go into `model.py`.

1. **Is it worth it?** Decorative and visible parts: pots, banks, lamps, ornaments. A bracket, jig or gauge → say that it
   gains nothing but print time. Faulty plain part (`./cad check` FAIL, or a probe that shows it does not work) → `/tweak` first.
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
5. **Iterate** `./cad detail <name> --look <look> --no-slice` (max 5; about 2 minutes each). Read `keep`, `holes`, `probe`, `walls` as
   function: a FAIL there is fixed in the recipe, never by loosening `add`/`cut`. `holes` = a detail broke through a wall; a ring you
   add on purpose → `loops=1`. Look at `out/detail.png` (plain left, detailed right) ONCE per round for `sculpt`, once for `wall`.
6. **Deliver.** Full `./cad detail <name> --look <look>`, send `out/detail.png`. Say: time and grams against the plain version, what
   stayed exact, supports, and that a print shows layer lines the picture does not. The user picks; commit `detail.py` with only the
   chosen look's files (`<name>-<look>.3mf`, `detail-<look>.md`, `.json`, `detail.png`), as in the CLAUDE.md workflow.

After a change of `model.py`, `./cad check` warns that the detailed file is outdated → run `./cad detail` again.
