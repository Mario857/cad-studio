# cad-studio

Code-first design of FDM parts for a **Bambu Lab H2C** (0.4 mm nozzle, 300×320×320 mm usable).
Each part is one parametric build123d script: `models/<category>/<name>/model.py`. `./cad check <name>` does
everything else (build, mesh + wall checks, gravity audit, print orientation, supports, Bambu Studio slice).

## Token budget rules (important — sessions are paid per token)

- Do NOT read anything in `models/*/out/` except `report.md`; never open STL/3MF/STEP/G-code or `.work/`.
- Do NOT open `preview.png` / `render.png` / `hero.png` unless the user asks you to look at it; `./cad render`
  (Blender sheet, slow) only on request or via `/look`.
- Do NOT explore `cadstudio/`, `cadlib/`, `.venv/` or build123d sources — the API you need is below.
  If a build123d call fails, fix it from the error message; look up source only after two failed tries.
- Do NOT read other models unless the user references them, or `./cad list` shows one that may already do the job
  (then its docstring only: `sed -n '1,/^"""$/p'`).
- Iterate with `./cad check <name> --no-slice` (fast); run the full `./cad check <name>` once at the end.
- At most 5 check iterations. If still FAIL, stop and report what blocks it and the options.
- Ask a question only if a critical dimension is unknowable; otherwise assume, and write assumptions
  in the model docstring.
- Final reply: ≤ 6 lines (what was made, key dims, print time/grams, UNVERIFIED sizes and assumptions, open WARNs, path to `.3mf`).

## Real-world waste prevention (a part that passes `./cad check` can still be trash)

The audit proves it slices and prints. Only the `probe` line says anything about whether it works, and only for the
probes you declare. Before the full design:

1. **Read `docs/lessons.md`** (short) and `models/*/*/PRINTLOG.md` only for the model you are tweaking.
2. **Tag every dimension in the docstring**, on its line:
   `MEASURED` = the user measured it, or a print confirmed it. `STANDARD` = published, name the source (M4 ISO 7046, 608; for
   `./cad objects` copy the status it prints). A nominal size from the user ("25 mm pipe") is UNVERIFIED if something must fit it.
   `DESIGN` = free choice, nothing real mates with it (plate thickness, radius). `UNVERIFIED` = everything else: photo,
   memory, "typical", "common", "should fit". Never tag a choice or a guess MEASURED: that switches the gate below off
   (the `spec` check WARNs about it).
3. **Gate on risk** (the check prints a `spec` line counting UNVERIFIED items):
   - Nothing UNVERIFIED that mates: design the real part directly. Soft or loose things (a robe loop, a cord with 5 mm of
     play) do not need a gauge: choose the size, tag it DESIGN, say so.
   - Any UNVERIFIED mating dimension (bore, slot, rod, frame thickness, shaft): do NOT make the final part first.
     Make a **fit gauge/coupon** (`./cad coupon <name> --feature "<desc>"`; graded sizes, numbered, ≤ ~15 min, ≤ ~10 g, only the mating feature) as its own
     model, and tell the user what to measure/try. Design the real part afterwards with the confirmed value.
   - `cost` line says risk HIGH (≥ 40 g or ≥ 60 min, never printed): finish the part, and offer a cut-down test piece in the
     reply (just the clip, 10 mm of the rail). Not a reason to stop.
4. **State the failure modes** in the docstring (`Risks:` line: what breaks first, how the user will find out).
5. **Prove the function with `probes`** (META, below): every screw/rod/pin hole along its real axis, driver access, loaded roots.
   A failed probe means the part does not work: fix the geometry, never move the probe to make it pass. The missing-probe WARN
   does not see every hole, so count them yourself.
6. **After the user prints it**, they run `./cad log <name> ok|fail|tweak "<note>"`. On `fail`/`tweak`, distil a
   rule into `docs/lessons.md`. Parts with an `ok` log are `validated`: change their dimensions only with a reason.
7. Pick material from `docs/materials.md` and the mechanism from `docs/mechanisms.md` (read only the relevant rows); `/design` runs the full staged protocol incl. an independent review subagent.

## Workflow

0. `./cad list <word>`: does a model for this already exist? Then change that one.
1. `./cad new <kebab-name> --category <dir>` (dirs: bathroom christmas construction garden home kitchen money music office outdoor pet phone) → edit `models/<category>/<name>/model.py` (docstring spec, `META`, params, `build()`).
2. `./cad check <name> --no-slice` → fix every FAIL; fix WARNs unless the reason is stated in META/docstring.
3. `./cad check <name>` (slices, give it 10 minutes; a fresh cloud session may wait for the slicer install).
   PASS only means "no FAIL". Done = no unexplained WARN, `slice` is not SKIP, the `.3mf` exists.
4. Commit `models/<category>/<name>/` including `out/` (`.3mf` is the print file) with message
   `<name>: <what changed>`, push a branch (never the default one) and offer a pull request: only pull requests run the
   model audit in CI. One commit per finished design, not per iteration.

## Model contract

- Units mm. Model coordinates = in-use orientation, Z up, part resting on z=0 if it stands.
- `build()` returns a build123d `Part` (or list of parts → printed together).
- `META`: `material` (PLA, PLA-MATTE, PLA-TOUGH, PETG, ABS, ASA, TPU, PC, or the exact name of one of
  the user's own presets), `quality` (draft | standard | strong | fine, or a user process preset name).
  When the user names a brand/colour/preset, run `./cad materials` once and use the exact name.
  `standing` (tip-over audit in use), `loads`
  (`[dict(at=(x,y,z), grams=g)]` carried in use), `print_orientation` ("auto" or `(rx, ry, rz)` deg),
  `supports`/`brim` ("auto" | "on" | "off"), `copies`, `assembly` (True = listed parts are in use positions: FAIL on overlap > 0.5 mm3),
  `mates` (`[dict(a=0, b=1, clearance=(min, max))]` part indices: WARN if the measured gap is outside the band).
- `probes=[dict(kind="hole", a=(x,y,z), b=(x,y,z), d=4.0, what="top wall screw")]`: a cylinder of diameter d from a to b, tested
  on the exact geometry (FAIL if not true). `hole` = open AND surrounded by material; `free` = nothing in the way; `solid` =
  completely filled; optional `part=i`. Build a/b from the parameters. Through holes: start and end outside the part. Blind holes: start outside, end 0.1 mm above the floor.
  Ad hoc: `./cad probe <name> "hole:0,-1,20>0,9,20:4"`. Holes without probes → WARN (CI refuses them).
- `force=[dict(at=(x,y,z), newtons=N, dir=(dx,dy,dz), root=((x,y,z),(nx,ny,nz)))]` (+ `loads`, also with `root`) runs the `strength` check.
  `root` = a point inside the section that carries the load (arm meets plate) + its normal: stress from the real section, WARN SF<3, FAIL <1.5.
  Each entry is checked on its own; they are not added up. Without `root` it only guesses where the part breaks. Creep, notches and infill are never included.
- `./cad check <name> --sweep` rebuilds with CLEAR/GAP/TOL float params ±0.1 mm and re-checks mesh + walls.
- A list is sliced exactly as placed: `fit` WARNs when parts overlap, touch or are < 0.2 mm apart (they print
  fused; threshold `fuse_gap_mm`, skipped with `assembly=True`). `mesh` WARNs on more bodies than declared parts (stray solid).
- Keep all dimensions as named UPPER_CASE parameters at the top so changes are one-line edits.

## FDM design rules (the audit enforces most of these)

- Walls ≥ 1.2 mm (≥ 2 mm structural); fail < 0.6 mm. Min feature ~0.8 mm. Text ≥ 5 mm tall, 0.6 mm deep.
- Overhangs ≤ 45° from vertical. Replace flat ceilings with 45° chamfers; holes that lie horizontal
  *as printed* and are > 10 mm → `teardrop_hole`.
- Bottom edges: 0.4 mm chamfer (elephant foot), never a fillet on the bed. Fillets fine elsewhere.
- Bridges ≤ 15 mm. Prefer designs that print with zero supports.
- Layers are weak in Z: for hooks/brackets/clips under bending, set `print_orientation` so the load
  runs along layers (the auto orientation optimizes printability, not strength).
- Fits: use `clearance(size, fit)`; vertical holes via `hole_d()`/`pin_hole()`. Threads: use heat-set
  inserts (`insert_hole`) or nut traps, not printed threads below M8.
- Free-standing parts need tip angle ≥ 12° incl. loads; widen the base on the reported weak side.

## cadlib (`from cadlib import *`)

Cutters point down (-Z) from z=0: place on the surface, then subtract. **Only right for a horizontal top face.** Any other
face needs a rotation, or the hole runs inside the plate or misses it.
With `c = bolt_hole(...)`, entering from:
top `Pos(x,y,z_top)*c`; bottom `Pos(x,y,z_bot)*Rot(180,0,0)*c`; +Y face `Pos(x,y_max,z)*Rot(-90,0,0)*c`;
-Y face `Pos(x,y_min,z)*Rot(90,0,0)*c`; +X face `Pos(x_max,y,z)*Rot(0,90,0)*c`; -X face `Pos(x_min,y,z)*Rot(0,-90,0)*c`.
- `rounded_box(l, w, h, radius=2, top_radius=0, bottom_chamfer=0.4)` → on bed, centered XY
- `teardrop_hole(d, length, along="Y"|"X")` → centered horizontal support-free hole
- `rib(length, height, thickness)` → triangular gusset, corner at origin, +X/+Z legs, centered on Y
- `label(text, size=6, depth=0.6)` → text solid z 0..depth
- `slot(length, width, depth)` → stadium slot cutter, long axis X
- `bolt_hole(size, depth, head="socket"|"csk"|None)`, `nut_trap(size, depth=None, rotation=0)`,
  `insert_hole(size, depth=None)` (short inserts; standard ones: depth = length + 1), `pin_hole(d, depth)`; sizes "M2".."M8";
  wood/wall screws `bolt_hole("W3.5"|"W4"|"W4.5"|"W5", depth, head="csk")`; `METRIC[size]` dims
- `clearance(size, fit="slide")`, `hole_d(nominal)`, `FIT` = press .10 (light push, not a real press) / snug .15 / slide .25 / loose .40
- `at(x, y, z, rx, ry, rz) * shape`, `ON_BED` align tuple
- `obj("aa-battery")["d"]` / `./cad objects [query]` = real-world mating dimensions (batteries, coins, bearings, phone, fasteners...).
  Check it BEFORE guessing a dimension; add new verified objects to `cadlib/objects.py`.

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
