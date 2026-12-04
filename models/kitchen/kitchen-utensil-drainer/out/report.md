# kitchen-utensil-drainer — PASS (3 warn)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | WARN | 73.94 cm3, bbox 180x100.5x113 mm, 3 body, 3352 tris — 3 bodies but build() declares 1 part: smallest is 2185.0 mm3 at (-60.0, -10.5, 24.5); stray solid / missing union, or return a list if they are separate parts |
| status | OK | draft |
| walls | OK | thinnest ~1.50 mm (p2), median 3.03 mm |
| spec | OK | all dims MEASURED, assumptions+risks stated |
| fit | OK | 3 parts print separately, closest pair 5.00 mm |
| use | OK | tips at 26.8 deg toward +Y incl. 300 g load (COM margin 38.6 mm) |
| orient | OK | fixed rot (0, 0, 0): support 23.3 cm2, overhang 24.8 cm2, contact 149.1 cm2, h 113 mm |
| support | WARN | supports ON (tree), brim off for 23.3 cm2 — redesign (chamfers <=45 deg, teardrops) to avoid |
| strength | OK | ~2.0 MPa peak vs 22 MPa Z (across layers), safety factor ~11.2 near [-21.5, 40.1, 111.3] [rough beam estimate, solid section] |
| slice | OK | 3h03m, 76.0 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | WARN | cost: ~76 g, 183 min, ~EUR 1.67; first print risk: HIGH; print a small prototype coupon of the critical features first |

## Files

- **stl**: `kitchen-utensil-drainer.stl`
- **step**: `kitchen-utensil-drainer.step`
- **print**: `kitchen-utensil-drainer.3mf`
- **preview**: `preview.png`
