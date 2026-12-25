---
name: design
description: Design a new 3D-printable part for the H2C from a description, with staged gates, functional probes and an independent review. Use whenever the user asks for a new part, holder, mount, bracket, adapter, box, jig, tool or fit gauge, even without typing /design. For a photo or sketch use fromphoto; for a change to an existing model use tweak.
argument-hint: <what it is, key sizes, what it attaches to / holds>
---
Design this part for the H2C: $ARGUMENTS

Follow CLAUDE.md. Do the stages in order. Stay terse: stage outputs live in the model docstring, not in chat.

**0. Context (cheap).**
- `./cad list <one word>` (try two synonyms): if a model may already do this job, read its docstring only. Same job → say so and
  `/tweak` it (no probes in it → call it unproven and probe its screws first). Different load, place or size → new model, and name the difference in the docstring.
- Read `docs/lessons.md`. If it mates with a real object, run `./cad objects <query>`; reuse entries, never re-guess them.

**1. Brief → docstring (before any geometry).**
- Function + environment (indoor/outdoor, heat, UV, wet, food contact, load that stays on) → material per `docs/materials.md`.
- Loads: static/dynamic N, direction, cycles → declare `force=` / `loads=` at the point where the load really acts.
- Every dimension with one tag: `MEASURED`, `STANDARD`, `DESIGN` or `UNVERIFIED` (meanings in CLAUDE.md).
  "Typical", "should fit" and "common size" are UNVERIFIED. Mechanism per `docs/mechanisms.md`.
- `Risks:` the 2-3 ways it will fail in real use. `Accept:` 3-5 pass/fail statements checkable on the real part
  (e.g. "slides onto 19 mm rod with light hand pressure", "holds 500 g for 24 h").

**2. Gate.** UNVERIFIED mating dimension → build only the fit gauge/coupon (`./cad coupon <name> --category <dir> --feature "<desc>"`),
with this brief in its docstring; full check, commit, push, reply with its `.3mf` path and what to try or report, and stop.
Otherwise continue. Soft or loose items are DESIGN, not a reason to stop.

**3. Function → probes (before polishing).** Turn each `Accept:` line that geometry can answer into a META probe:
- every screw/rod/pin: `hole` along its real axis (blind holes: end 0.1 mm above the floor);
- the same screw from the side you stand on, two `free` probes: d = 1.5 x screw size (M4 → 6) from 0.5 mm below the surface to
  the surface (the head recess is on this side), and d = 12 from the surface to 60 mm out (screw head and bit get there);
- every loaded root (hook to plate, arm to base): `solid` across the joint;
- anything that must slide in, swing or hang: `free` along its path. A hook's tip must rise, so the load cannot slide off.

Write probe points from the same UPPER_CASE parameters as the geometry, but work out the axis from how the part is
used, never by copying the cutter's own position: a probe that repeats the cutter's mistake proves nothing.

**4. Build + verify.** Iterate `./cad check <name> --no-slice` (max 5). A failed `probe` means the part does not work:
fix the geometry, do not move the probe to make it pass. For parts with clearances also run `--sweep`; for assemblies
set `assembly`/`mates`. Then read what PASS does not tell you:
- `mesh` bbox: does it match the size you intended? A missing plate still passes.
- `orient` auto optimises printability, not strength. Hooks/brackets/clips: set `print_orientation` so layers run along the arm.
- `support`: "contact 0.0" or "tips at 0 deg" is not printable; choose a flat face yourself.
- `strength` without a declared `root` is a guess. Give every arm, hook and bracket load its `root`, and compare the
  reported MPa once with sigma = 6*F*L/(b*h^2). On a wall mount check two roots: the arm, and the plate just below the screws. Off by a factor: the load point, direction or root is wrong.
- A check that did not run (SKIP, error) has shown nothing. Do not report it as passed.
- Dropping or shrinking a feature the user asked for, to get a build or check through, is a different design: say so.

Fix every FAIL and WARN (or justify the WARN in the docstring), then one full `./cad check <name>`.

**5. Independent review.** Spawn ONE fresh subagent (Agent tool, general-purpose) with the paths of `model.py` and
`out/report.md` and this instruction: "Act as a skeptical print-farm engineer. The docstring is a claim, not evidence.
For each Accept line, check with `./cad probe <name> "hole|free|solid:x,y,z>x,y,z:d"` using axes you derive yourself
from how the part is used. Then list the top 5 ways it fails or wastes a print, citing lines. Do not edit files.
Reply <= 10 lines." No subagent available → do it yourself and say it was not independent. Fix valid issues (max 1 extra round); record the rest under `Risks:`.

**6. Deliver.** No slicer (`slice` SKIP/FAIL "missing") → say the part is unsliced and has no `.3mf`. Commit `models/<category>/<name>/`, push. Reply <= 6 lines: what, key dims, time/grams/cost,
UNVERIFIED list (what to measure), the `Accept:` tests to run. Claim "fits", "holds" or "clears" only for what a probe,
root stress or print has shown; name the rest as untested. End with "after printing: /printed <name> ok|fail|tweak <note>".
