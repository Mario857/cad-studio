# pegboard-tool-hook — PASS (3 warn)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 22.47 cm3, bbox 30x75x35.7 mm, 1 body, 756 tris |
| status | OK | draft |
| walls | OK | thinnest ~5.99 mm (p2), median 8.0 mm |
| spec | OK | all dims MEASURED, assumptions+risks stated |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (90, 0, 0): support 12.9 cm2, overhang 12.9 cm2, contact 0.6 cm2, h 75 mm |
| support | WARN | supports ON (tree), brim on for 12.9 cm2 — redesign (chamfers <=45 deg, teardrops) to avoid; wobbly on bed (tips at 5 deg) |
| strength | WARN | ~19.8 MPa peak vs 45 MPa XY (along layers), safety factor ~2.3 near [-14.3, 58.0, 12.7] [rough beam estimate, solid section] — below target 3 |
| slice | OK | 1h22m, 17.0 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | WARN | cost: ~17 g, 82 min, ~EUR 0.37; first print risk: HIGH; print a small prototype coupon of the critical features first |

## Files

- **stl**: `pegboard-tool-hook.stl`
- **step**: `pegboard-tool-hook.step`
- **print**: `pegboard-tool-hook.3mf`
- **preview**: `preview.png`
