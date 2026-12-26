# Lessons (read before designing; append when a real print fails)

Rule: every entry = symptom → cause → rule. Keep each ≤ 3 lines. Add via `./cad log <name> fail "<note>"`
then distil here. Entries marked (seed) are inferred from history, (geometry) are proven on the model, neither is confirmed by a print yet.

- (geometry, 2026-12-25) Nine wall/desk mounts passed every check without usable screw holes: `bolt_hole` points down, and in an
  upright plate it drilled inside the plate or missed it → use `wall_screw` + `screw_probes`, one pair per screw.
- (geometry, 2026-12-25) A cut that misses the part removes nothing and raises no error: slots and holes that exist only in the
  code → treat a `cuts` WARN as a missing feature until shown harmless.
- (geometry, 2026-12-25) 8 of 35 repaired parts passed every check and still failed in use: a washer that cannot enter, plates that roll
  off one rail, cards held by nothing → probe with the real object's size, step by step, and name what holds it.
- (geometry, 2026-12-25) `copies=N` printed N-1 parts until this date (slicer option counts the total) → compare the plate with the order.
- (user, 2026-12-26) 41 models said `supports="off"` against the check. Looked at one by one: 38 right (bridges < 13 mm, engraved letters,
  ledges <= 2 mm), 3 wrong (26 and 28 mm ceilings, the pig) → measure the span; ≤ 15 mm: `unsupported="..."` with that number, more: supports.
- (geometry, 2026-12-26) Nostrils carved deeper than the wall opened the piggy bank's inside; mesh, walls and slice were all fine →
  after any carving compare the number of through holes (`holes` check of `./cad detail`).
- (geometry, 2026-12-26) `supports="plate"` still let trees grow through a belly hole up to a flat roof ridge → end inner ceilings in a
  sharp ridge at 45 deg (`k.hollow` does), and above any opening in the floor no flat ceiling.
- (geometry, 2026-12-25) `Polygon` points in clockwise order make `extrude` go the other way (z -3..0, not 0..3), so the solid or
  cutter lands beside the part → list points counter-clockwise, or use `both=True`; check the bbox.
- (geometry, 2026-12-25) guitar-wall-hanger: gusset in front of the bottom screw → `free` probe for the driver, not only the hole.
- (seed) Thin walls (<1.2 mm) next to screw holes crack → keep ≥ 2 mm around any screw/insert; the audit's
  walls check passes at 0.6 mm but that is only "slices", not "survives".
- (seed) Mating parts printed at nominal size do not fit → never trust nominal; use `clearance()`, and when
  the mate is an object you do not have measured, print a fit gauge first (`./cad coupon`).
- (seed) Parts that hold a load in bending split along layers → set `print_orientation` so load runs along layers.
- (seed) ABS/ASA/PC warp on big flat footprints → corner brim, avoid > 100 mm flat slabs, round the corners.
