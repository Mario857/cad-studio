# cad-studio

Code-first design of FDM parts for Bambu Lab printers: default **H2C** (0.4 mm nozzle, 300x320x320 mm usable); for another one
add `--printer p1s|p2s|x1c|a1|a1-mini` to `./cad check`. One part = one parametric build123d script,
`models/<category>/<name>/model.py`. `./cad check <name>` builds, audits, orients and slices it; commands take `<name>` or
`<category>/<name>`. New part: `design` skill. Change: `tweak` skill.

## Token rules (sessions are paid per token)

- In `models/*/*/out/` read only `report.md`; never STL/3MF/STEP/G-code or `.work/`.
- Images: ONE look at `out/preview.png` per new part, once the check is clean. Otherwise none, and no `./cad render`,
  unless the user asks (`/look`).
- Do not explore `cadstudio/`, `cadlib/`, `.venv/` or build123d sources: the API is below. Fix a failed call from its
  error message; look up source only after two failed tries.
- Other models: only if the user names one or `./cad list` shows one that may do the job, docstring only (`sed -n '1,/^"""$/p'`).
- At most 5 check iterations. Still FAIL → stop, report what blocks it and the options.
- Ask only if a critical dimension is unknowable; otherwise assume and write it under `Assumptions:`.
- Final reply ≤ 6 lines: what, key dims, time/grams, UNVERIFIED sizes and assumptions, open WARNs, path to the `.3mf`.

## Waste prevention (a part that passes the check can still be trash)

Only the `probe` line says whether a part works, and only for the probes you declare.

1. Read `docs/lessons.md`, the matching rows of `docs/materials.md` and `docs/mechanisms.md`, and `PRINTLOG.md` of a model you change.
2. Tag every dimension in the docstring, on its line:
   - `MEASURED`: the user measured it, or a print confirmed it. Never a choice or a guess: that switches off the gate in 3.
   - `STANDARD`: published, name the source (M4 ISO 7046, 608). From `./cad objects`: copy the status it prints.
   - `DESIGN`: free choice, nothing real mates with it (plate thickness, radius; a robe loop or cord with 5 mm of play).
   - `UNVERIFIED`: everything else: photo, memory, "typical", "should fit", a nominal size ("25 mm pipe") that something must fit.
3. Gate. An UNVERIFIED **mating** size (bore, slot, rod, shaft) → do not make the final part. Make a fit gauge
   (`./cad coupon <name> --feature "<desc>"`: graded, numbered, ≤ 15 min, ≤ 10 g), say what to try, and design the
   part with the confirmed size. `cost` risk HIGH → finish the part and offer a cut-down test piece; not a reason to stop.
4. Docstring lines: `Assumptions:`, `Risks:` (what breaks first, how the user notices), `Accept:` (tests on the real part) and
   `Loads:` (what it carries, where, permanent or not; or "none"). No META `force`/`loads` and not "none" → `strength` WARN.
5. Probe every screw/rod/pin hole, driver access and loaded root. A failed probe means the part does not work: fix the
   geometry, never move the probe. CI refuses holes without probes, but it does not
   see every hole: count them yourself.
6. Print results: `/printed`. A `validated` part (`ok` log) fits: change its dimensions only with a reason.

## Workflow

0. `./cad list <word>`: a model for this exists → change that one.
1. `./cad new <kebab-name> --category <dir>`: bathroom christmas construction garden home kitchen money music office outdoor
   pet phone, else misc. Edit its `model.py`.
2. `./cad check <name> --no-slice` until only slicing is open; a WARN you keep needs its reason in the docstring.
   Clearances: once with `--sweep` (CLEAR/GAP/TOL float parameters ±0.1 mm).
3. `./cad check <name>` once (allow 10 minutes; a new cloud session may first install the slicer). Done = it prints
   `ready to print: yes`. PASS alone is not done; `no — ...` names what is open.
4. Commit the model folder with `out/` as `<name>: <what changed>`, push a branch (never the default one), offer a pull request
   (CI audits models there and on pushes to main). One commit per finished design.

Many models → `./cad recheck [names|--all|--stale]` (one process, no slicing), never a loop of checks.

## Model contract

- mm. Coordinates = in-use orientation, Z up, standing on z=0 if it stands. Every dimension is an UPPER_CASE parameter at the top.
- `build()` returns a `Part`, or a list printed together exactly as placed (< 0.2 mm apart → fused, WARN).
- `META`: `material` = a family (PLA PLA-MATTE PLA-TOUGH PETG ABS ASA TPU PC), never a brand or preset. The user names a
  filament → write its family; `config/filaments.toml` maps families to the user's own filaments per printer.
  `quality` draft | standard | strong | fine. `standing` (tip-over audit).
  `print_orientation` "auto" | `(rx, ry, rz)`. `supports`/`brim` "auto" | "on" | "off". `copies`.
  `assembly=True`: parts are in use positions, overlap FAILs. `mates=[dict(a=0, b=1, clearance=(min, max))]` (part indices).
  If `build()` is the print layout, define `assembled()` returning the in-use solids. `./cad check` audits that pose:
  desk contact, overlaps, tip with `assembled_loads()`, and `assembled_probes()`. A kit with no use pose FAILs.
- `loads=[dict(at=(x,y,z), grams=g)]`, `force=[dict(at=(x,y,z), newtons=N, dir=(dx,dy,dz))]` → `strength`. Give each
  `root=((x,y,z),(nx,ny,nz))`: a point inside the section that carries it (arm meets plate) + its normal; without it the result is
  a guess. Needed safety factor: 3, permanent loads 5 (creep). Entries with the same root add up; notches and infill are ignored.
- `probes=[dict(kind="hole", a=(x,y,z), b=(x,y,z), d=4.0, what="hinge pin")]`: a cylinder from a to b, tested on the exact
  geometry; optional `part=i`. Build a/b from the parameters.
  `hole`: open at both ends, surrounded by material (start and end outside the part). `blind`: open at a, material beyond b
  (inserts; b 0.1 mm above the floor). `slot`: like hole, for keyholes and adjustment slots. `free`: nothing in the way. `solid`: all material.
  Ad hoc: `./cad probe <name> "hole:0,-1,20>0,9,20:4"`.
- `cuts` WARN = a subtraction removed nothing: the cutter misses the part. Fix it; harmless → `# cut: optional` on that line.

## FDM rules

NOT checked, so check them yourself: bridges, text size, bed chamfer, food/heat/electrical safety.
- Walls ≥ 1.2 mm (< 0.6 FAILs), ≥ 2 mm structural or around screws. Features ≥ 0.8 mm. Text ≥ 5 mm tall, 0.6 deep.
- Overhangs ≤ 45° from vertical: chamfer instead of flat ceilings; holes lying horizontal *as printed* and > 10 mm →
  `teardrop_hole`. Bridges ≤ 15 mm. Prefer zero supports.
- Bed edges: 0.4 mm chamfer, never a fillet.
- Layers are weak in Z: hooks/brackets/clips need a `print_orientation` with the load along the layers; auto ignores strength.
- Below M8 no printed threads: `insert_hole` or nut trap.
- Free-standing: tip angle ≥ 12° incl. loads; widen the reported weak side.

## cadlib (`from cadlib import *`)

**Screws** (sizes "W3.5" "W4" "W4.5" "W5" wood/wall, "M2".."M8"): always this pair, already turned the right way.
```python
S = ("W4", (0, PLATE_T, 40), "-Y", PLATE_T)   # size, `at`, `into`, thickness; define it above META
part -= wall_screw(*S)                        # head="csk"
probes=[*screw_probes(*S, what="top screw")]  # in META: hole + driver access
```
`at` = where the head sits, on the surface facing the person with the screwdriver (room side). `into` = the way the screw is
driven, "+X".."-Z": towards the wall. Both use the same `S`, so a wrong `into` passes the probes: check it against the use.
Other cutters point down (-Z) from z=0: place on a top face, subtract. Side or bottom face: `Rot` first, then prove it with a probe.
- `insert_hole(size, depth=None)` (short inserts; standard ones: depth = length + 1), `nut_trap(size, depth=None, rotation=0)`,
  `pin_hole(d, depth)`, `slot(length, width, depth)` long axis X; `METRIC[size]` dims
- `rounded_box(l, w, h, radius=2, top_radius=0, bottom_chamfer=0.4)` on bed, centred XY
- `teardrop_hole(d, length, along="Y"|"X", tip="+Z")` centred; tip = up as printed
- `rib(length, height, thickness)` gusset: corner at origin, legs +X/+Z, centred on Y; `label(text, size=6, depth=0.6)` z 0..depth
- `clearance(size, fit="slide")` = size + play; per side: press .10 (light push) snug .15 slide .25 loose .40. `hole_d(nominal)`
  for vertical holes
- `at(x, y, z, rx, ry, rz) * shape`; `ON_BED` align tuple
- `obj("aa-battery")["d"]` / `./cad objects [query]`: real mating sizes (batteries, bearings, phones...). Look BEFORE guessing;
  add new verified ones to `cadlib/objects.py`.

## build123d cheat sheet (algebra mode)

```python
Box(l, w, h, align=ON_BED); Cylinder(r, h, align=ON_BED); Cone(r1, r2, h); Sphere(r)
Pos(x, y, z) * shape; Rot(rx, ry, rz) * shape; a + b; a - b; a & b
extrude(Plane.XY * sketch, amount, both=False)  # Plane.XZ: local y = +Z; Plane.YZ: local x = +Y, y = +Z
revolve(Plane.XZ * profile, Axis.Z, 360)        # profile at x>0
loft([Plane.XY * s1, Plane.XY.offset(h) * s2]); sweep(Plane.YZ * s, path=Line/Spline/Polyline)
Rectangle(w, h); RectangleRounded(w, h, r); Circle(r); Ellipse(a, b); RegularPolygon(r, n)
Polygon((x, y), ..., align=None); SlotOverall(l, w); Text("t", font_size=s)
offset(sketch_or_part, amount); mirror(part, about=Plane.YZ); split(part, bisect_by=Plane.XY)
fillet(part.edges().filter_by(Axis.Z), r); chamfer(part.edges().group_by(Axis.Z)[0], d)
part.edges().group_by(Axis.Z)[-1]  # top edges; .faces().sort_by(Axis.Z)[-1] top face
part.edges().filter_by(GeomType.CIRCLE); Locations((x, y), ...) / GridLocations(dx, dy, nx, ny) * shape
shell: offset(part, -t, openings=part.faces().sort_by(Axis.Z)[-1])
```
Fillet failures: reduce radius or fillet before booleans. Keep booleans simple; union then cut.
