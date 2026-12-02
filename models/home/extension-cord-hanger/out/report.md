# extension-cord-hanger — PASS (3 warn)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | WARN | 171.07 cm3, bbox 70x112.5x207.5 mm, 2 body, 1272 tris — 2 bodies but build() declares 1 part: smallest is 26972.89 mm3 at (0.0, 95.0, -40.0); stray solid / missing union, or return a list if they are separate parts |
| status | OK | draft |
| walls | OK | thinnest ~10.00 mm (p2), median 24.98 mm |
| spec | OK | all dims MEASURED, assumptions+risks stated |
| fit | OK | 2 parts print separately, all > 0.2 mm apart |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | -Y down: support 7.6 cm2, overhang 13.4 cm2, contact 92.6 cm2, h 112 mm [next: stable face 82.9; top down 186.6] |
| support | WARN | supports ON (tree), brim off for 7.6 cm2 — redesign (chamfers <=45 deg, teardrops) to avoid |
| strength | OK | ~4.4 MPa peak vs 25 MPa Z (across layers), safety factor ~5.7 near [-0.0, 99.3, 31.9] [rough beam estimate, solid section] |
| slice | OK | 1h40m, 69.2 g (0.20mm Standard @BBL H2C + Bambu PLA Basic @BBL H2C) |
| cost | WARN | cost: ~69 g, 100 min, ~EUR 1.38; first print risk: HIGH; print a small prototype coupon of the critical features first |

## Files

- **stl**: `extension-cord-hanger.stl`
- **step**: `extension-cord-hanger.step`
- **print**: `extension-cord-hanger.3mf`
- **preview**: `preview.png`
