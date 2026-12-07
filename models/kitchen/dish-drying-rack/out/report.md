# dish-drying-rack — PASS (3 warn)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | WARN | 195.6 cm3, bbox 220x180x34 mm, 3 body, 1416 tris — 3 bodies but build() declares 1 part: smallest is 3361.51 mm3 at (80.0, -50.0, 19.1); stray solid / missing union, or return a list if they are separate parts |
| status | OK | draft |
| walls | OK | thinnest ~3.00 mm (p2), median 11.99 mm |
| spec | OK | all dims MEASURED, assumptions+risks stated |
| fit | OK | 3 parts print separately, closest pair 1.50 mm |
| use | OK | tips at 74.4 deg toward +X incl. 1400 g load (COM margin 85.6 mm) |
| orient | OK | +X down: support 24.7 cm2, overhang 26.9 cm2, contact 27.8 cm2, h 220 mm [next: -X down 286.1; as modeled 365.2] |
| support | WARN | supports ON (tree), brim on for 24.7 cm2 — redesign (chamfers <=45 deg, teardrops) to avoid; wobbly on bed (tips at 3 deg) |
| strength | OK | ~1.8 MPa peak vs 25 MPa Z (across layers), safety factor ~13.7 near [-107.6, 85.8, 6.7] [rough beam estimate, solid section] |
| slice | OK | 6h27m, 217.1 g (0.20mm Standard @BBL H2C + Bambu PLA Basic @BBL H2C) |
| cost | WARN | cost: ~217 g, 387 min, ~EUR 4.34; first print risk: HIGH; print a small prototype coupon of the critical features first |

## Files

- **stl**: `dish-drying-rack.stl`
- **step**: `dish-drying-rack.step`
- **print**: `dish-drying-rack.3mf`
- **preview**: `preview.png`
