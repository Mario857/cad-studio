# desk-tape-dispenser — PASS (2 warn)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 95.09 cm3, bbox 100x91.5x63.5 mm, 1 body, 1140 tris |
| status | OK | draft |
| walls | OK | thinnest ~1.30 mm (p2), median 16.85 mm |
| spec | OK | all dims MEASURED, assumptions+risks stated |
| use | OK | tips at 58.6 deg toward +Y incl. 10 g load (COM margin 27.1 mm) |
| orient | OK | as modeled: support 6.1 cm2, overhang 7.0 cm2, contact 63.6 cm2, h 64 mm [next: stable face 60.0; +X down 66.7] |
| support | WARN | supports ON (tree), brim off for 6.1 cm2 — redesign (chamfers <=45 deg, teardrops) to avoid |
| strength | OK | ~0.0 MPa peak vs 25 MPa Z (across layers), safety factor ~694.4 near [25.0, 30.7, 27.8] [rough beam estimate, solid section] |
| slice | OK | 1h01m, 41.0 g (0.20mm Standard @BBL H2C + Bambu PLA Basic @BBL H2C) |
| cost | WARN | cost: ~41 g, 61 min, ~EUR 0.82; first print risk: HIGH; print a small prototype coupon of the critical features first |

## Files

- **stl**: `desk-tape-dispenser.stl`
- **step**: `desk-tape-dispenser.step`
- **print**: `desk-tape-dispenser.3mf`
- **preview**: `preview.png`
