---
name: tweak
description: Change an existing model (size, fit, material, feature, strength) and re-slice it. Use whenever the user wants something different about a part that already exists, in models/ or in the print library, even without typing /tweak.
argument-hint: <model-name> <what to change>
---
Change an existing model: $ARGUMENTS

1. **Find it.** `./cad list <word>`; not in `models/` → `library` get; two candidates → take the likelier one and name it in the reply. Read `docs/lessons.md`, then only
   `models/<category>/<name>/model.py`, `PRINTLOG.md` if present (real print history: honour it), and `out/report.md`
   if the change relates to an audit result.
2. **Protect what works.** A `validated` part has been printed and fits: leave its mating dimensions alone unless they are
   the request, and state the reason in the docstring.
3. **Change the least.** Prefer editing UPPER_CASE parameters. Before running, name what depends on the one you change
   (wall left around a hole, screw access, bed size, tip angle, mating part in another model). Update the docstring too.
4. **Bring it up to standard where you touch it.** Screw/pin holes without `probes` → add them; a brand or preset as
   `material` → its family; no `Loads:` line → add it.
   `MEASURED` on a chosen or typical value → retag `DESIGN` or `UNVERIFIED`. If a probe shows the part never worked,
   say so first: that matters more than the tweak.
5. **New mating size that nobody measured** → fit gauge first (CLAUDE.md gate); leave the real part unchanged until it is confirmed.
6. `./cad check <name> --no-slice` until clean. The change touches a mating or loaded feature → independent review with its
   `Review:` line (`/design` stage 5). Then one full `./cad check <name>`; explain any jump in grams, minutes or WARNs
   (note the old values from `out/report.md` first).

Then the `library` skill. Reply in ≤ 4 lines: what changed (old → new), what it affects, time/grams,
what to test on the next print.
