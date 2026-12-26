---
name: look
description: Visually review a model's rendered review sheet. Costs image tokens, so use it only when the user asks to look at, see or visually check a model.
argument-hint: <model-name> [what to look for]
---
Review this model visually: $ARGUMENTS

1. If the question is really yes/no geometry (does the hole go through, does it clear), answer it with
   `./cad probe <name> "hole|blind|free|solid:x,y,z>x,y,z:d"` first: exact, and no image tokens.
2. Read the docstring and note what must be visible: each mating feature, the load path, what faces the user.
3. Run `./cad render <name>`; add `--cut x|y|z[=mm]` through the feature in question when it is about the inside
   (default cut: middle of the biggest body). Open `models/<category>/<name>/out/render.png` ONCE.
   If it prints `render FAIL`, fall back to `./cad preview <name>` and `out/preview.png`.
4. Judge the picture against the docstring, not against whether it looks plausible:
   - screw holes visible from the wall side AND from the room side; heads reachable;
   - every feature the docstring names is there, attached, and the right way up (hook tips rise);
   - section cut: no hidden voids, no thin skin, roots as thick as claimed;
   - as-printed pose: flat face down, no islands, layers along the loaded arm.
5. Report in ≤ 5 lines: problems with the view they show in, or "matches the spec". Say what the views could not show.
   Fix only clear errors, then follow the CLAUDE.md workflow. Add a probe for any fault a probe would have caught.
