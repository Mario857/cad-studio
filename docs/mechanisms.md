# Mechanism rules of thumb (FDM, 0.4 mm nozzle). Not yet confirmed by prints: update after real results.

- **Press/slip fit**: use `clearance()` / `hole_d()`; `"press"` is only a light push (it is still clearance), so secure or glue it; calibrate once with `./cad calibrate`. Print a gauge when mate is UNVERIFIED.
- **Which cutter**: machine screw + nut/insert → `bolt_hole("M4", ...)`. Wall, wood, anchor → wood screw `bolt_hole("W4", t, head="csk")`,
  sizes W3.5 W4 W4.5 W5; a 4.5 mm wood screw does not fit the M4 cutter.
- **Screw into plastic**: heat-set insert (`insert_hole`) for reuse; boss wall ≥ 2 mm around hole; never < 1.2 mm.
- **Cantilever snap-fit**: strain ≈ 1.5·t·δ / L² (t arm thickness, δ deflection, L length). Keep ≤ ~1% for PLA-TOUGH/PETG/ABS,
  avoid PLA. Arm length ≥ 8·t; root fillet ≥ 0.5·t; arm runs ALONG layers (print the arm lying down). Add a 1-2 mm lead-in ramp.
- **Living hinge**: PETG/TPU only, 0.4-0.6 mm web along layers; prefer a pin hinge (clearance 0.3 mm) in rigid materials.
- **Pin hinge**: pin print orientation parallel to bed; Ø ≥ 3 mm; clearance `FIT["slide"]`.
- **Hooks / brackets under bending**: load along layers; thickness ≥ 3 mm at the root; gusset `rib()` at inside corners.
- **Anything on a wall**: the load tries to peel the top off, so pull on the top screw ≈ load × reach / height from plate bottom to that
  screw. Tall plate, one screw high up. Hook tips rise ≥ 8 mm. Keep a 12 mm wide driver path (head + bit holder) in front of every screw.
- **Root of an arm**: sigma = 6·F·L/(b·h²), h in the bending direction. Doubling h gives 4× the strength, doubling b only 2×.
  Count hand loads and drops as 2-3× the weight.
- **Fixing to the wall**: name it in the docstring and the reply: wall type (UNVERIFIED if not told), anchor to match, screw length =
  plate + tile/plaster + anchor depth, stainless in wet rooms. The anchor usually fails before the plastic.
- **Wall mount (screw/adhesive)**: screws need countersink + ≥ 2 mm floor; VHB tape needs ≥ 60 cm² per kg of static load (3M rule), more if the load peels, else use screws; flat, clean, low-energy-surface warning.
- **Springs**: do not print compression springs; use a printed flex arm only in PETG/PC/TPU, or buy a metal spring.
- **Threads**: no printed threads < M8; use inserts/nut traps.
- **Large flat parts (> 100 mm)**: warp risk in ABS/ASA/PC: rounded corners, brim, ribs instead of thick slabs.
- **Tolerance stack**: more than 2 mating features in a chain → add 0.2 mm slack each or make one adjustable (slot instead of hole).
