---
name: design
description: Design a new 3D-printable part for a Bambu Lab printer from a description, with staged gates, functional probes and an independent review. Use whenever the user asks for a new part, holder, mount, bracket, adapter, box, jig, tool or fit gauge, even without typing /design. For a photo or sketch use fromphoto; for a change to an existing model use tweak.
argument-hint: <what it is, key sizes, what it attaches to / holds>
---
Design this part: $ARGUMENTS

Follow CLAUDE.md; this adds the order and the parts it leaves out. Stage outputs live in the model docstring, not in chat.
No question needs an answer to go on: assume, write it down, let the user correct it.

**0. Context.** `./cad list <word>`, two synonyms. A model with the same job → say so and `/tweak` it (no probes in it →
unproven: probe its screws first). Different load, place or size → new model; name the difference in the docstring.
Then `docs/lessons.md`, and `./cad objects <query>` for every real object it mates with.

**1. Brief → docstring, before any geometry.**
- Function, environment (heat, UV, wet, food contact), material and why. A printer other than H2C → name it here.
- `Loads:` size, direction, cycles, permanent or not; declare the same in META where the load really acts.
- Every dimension with its tag. Mechanism.
- `Risks:` 2-3 ways it fails in real use. `Accept:` 3-5 pass/fail tests on the real part ("slides onto the 19 mm rod with
  light hand pressure", "holds 500 g for 24 h").

**2. Gate.** UNVERIFIED mating size → only the fit gauge, with this brief in its docstring: `./cad coupon`, full check,
`library` add, reply with its `.3mf` path and what to try and report. Stop there. In the gauge, tag the tested sizes `DESIGN`: they are
the range it offers, and an UNVERIFIED tag would keep the gauge itself from being ready to print.

**3. Function → probes, before polishing.** One META probe for each `Accept:` line that geometry can answer:
- screws: `screw_probes`; inserts: `blind`; rods and pins: `hole`;
- every loaded root (hook to plate, arm to base): `solid` across the joint;
- anything that slides in, swings or hangs: `free` along its path. A hook's tip must rise, so the load cannot slide off.

Act out the use once, step by step: mount, insert, load, bump, take out. Probe each step with the size of the REAL object (the
15 mm washer, not its nut; the 270 mm plate, not a small one), largest and smallest it must take. What holds the object: a stop
or a measured squeeze? Friction alone is not an `Accept:`. State the largest size that fits, not the one you hoped for.

Work out each axis from how the part is used, not from the cutter: a probe that repeats the cutter's mistake proves nothing.

**4. Build.** Iterate `./cad check <name> --no-slice` (max 5). Parts that join need `assembled()` with `assembled_probes()`: `docs/kits.md`. Then read what PASS hides:
- `mesh` bbox: the size you intended? A missing plate still passes.
- `support`: "contact 0.0" or "tips at 0 deg" cannot be printed: choose a flat face yourself.
- `strength`: every arm, hook and bracket load has its `root` at the WEAKEST section (the neck of a handle, not its thick end); on
  a wall mount also check the plate just below the screws. Compare
  the MPa once with 6*F*L/(b*h^2). Off by a factor → wrong load point, direction or root.
- SKIP or an error has shown nothing. Do not report it as passed.
- You dropped or shrank a feature the user asked for → that is a different design: say so.

Clean → open `out/preview.png` once: every feature the docstring names is there, attached, the right way up, flat face down.

**5. Independent review, before slicing.** Spawn ONE fresh subagent (Agent tool, general-purpose) with the paths of `model.py`
and `out/report.md` and this instruction: "Act as a skeptical print-farm engineer. The docstring is a claim, not evidence.
For each Accept line, check with `./cad probe <name> "hole|blind|free|solid:x,y,z>x,y,z:d"` using axes you derive yourself
from how the part is used and real object sizes: act out mounting, inserting, loading, removing. Then list the top 5 ways it fails or wastes a print, citing lines. Do not edit files.
Reply <= 10 lines." No subagent available → do it yourself. Fix valid issues (one extra round), put the rest under
`Risks:`, and add one docstring line, `Review: <what was checked>; <what was found>`; done by yourself →
`Review: not independent; ...`.

**Looks.** A part people look at (planter, figure, lamp, gift) whose plain shape is bare or crude → decide with step 1 of the
`detail` skill whether it gets a detailed version, and make it after step 6's check. Anything functional: skip this silently.

**6. Deliver.** Full `./cad check <name>`, then the `library` skill. No slicer → say the part is unsliced and has no `.3mf`. Add to the
CLAUDE.md reply: what to measure, which `Accept:` tests to run, and "after printing: /printed <name> ok|fail|tweak <note>".
Claim "fits", "holds" or "clears" only for what a probe, root stress or print has shown; call the rest untested.
