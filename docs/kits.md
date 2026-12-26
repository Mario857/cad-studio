# Parts that join (kits)

`build()` is the print plate. It proves nothing about use, so a model whose parts join also defines, in the same coordinates
as use (Z up, resting on z=0):

- `assembled()` → list of solids, each moved to where it sits in use. Not the plate again: that FAILs. `./cad check` tests that
  nothing overlaps by more than 0.5 mm3, that it rests on z=0 and does not tip over.
- `assembled_probes()` → probes as in META, but in the use pose: a pin passes both parts, the lid clears the box, the cable has
  room. Without any, the part is not ready to print.
- `assembled_loads()` → `[dict(at=(x, y, z), grams=g)]` carried in use, for the tipping check.

Several positions: `def assembled(setting)` plus `SETTINGS = (1, 2, 3)` (or `ANGLES`, counted from 1). Every one is checked.

Parts that never join (tags, shims, a pair of brackets) → `loose_set=True` in META. Already placed as in use by `build()` →
`assembly=True`. Do not use either to silence the check on a real kit.

Smallest example: `models/examples/coaster-holder/model.py`.
