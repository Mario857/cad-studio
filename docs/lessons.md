# Lessons (read before designing; append when a real print fails)

Rule: every entry = symptom → cause → rule. Keep each ≤ 3 lines. Add via `./cad log <name> fail "<note>"`
then distil here. Entries marked (seed) are inferred from history, (geometry) are proven on the model, neither is confirmed by a print yet.

- (geometry, 2026-12-25) Nine wall/desk mounts passed every check without usable screw holes: `bolt_hole` points down, and in an
  upright plate it drilled inside the plate or missed it → rotate the cutter to the face, add one `hole` probe per screw.
- (geometry, 2026-12-25) guitar-wall-hanger: gusset in front of the bottom screw → `free` probe for the driver, not only the hole.
- (seed) Thin walls (<1.2 mm) next to screw holes crack → keep ≥ 2 mm around any screw/insert; the audit's
  walls check passes at 0.6 mm but that is only "slices", not "survives".
- (seed) Mating parts printed at nominal size do not fit → never trust nominal; use `clearance()`, and when
  the mate is an object you do not have measured, print a fit gauge first (see models/music/guitar-knob-fit-gauge).
- (seed) Parts that hold a load in bending split along layers → set `print_orientation` so load runs along layers.
- (seed) ABS/ASA/PC warp on big flat footprints → corner brim, avoid > 100 mm flat slabs, round the corners.
