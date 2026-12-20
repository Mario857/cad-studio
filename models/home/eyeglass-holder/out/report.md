# eyeglass-holder — PASS (1 warn)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 139.51 cm3, bbox 160x166.2x80 mm, 1 body, 1032 tris |
| status | OK | draft |
| walls | OK | thinnest ~1.24 mm (p2), median 13.77 mm |
| spec | OK | all dims MEASURED, assumptions+risks stated |
| use | OK | tips at 68.7 deg toward -Y incl. 25 g load (COM margin 52.0 mm) |
| orient | OK | as modeled: support 0.0 cm2, overhang 0.3 cm2, contact 103.4 cm2, h 80 mm [next: +Y down 272.4; -Y down 274.9] |
| support | OK | supports off, brim off |
| strength | OK | ~0.4 MPa peak vs 22 MPa Z (across layers), safety factor ~59.5 near [-0.0, 139.1, 1.3] [rough beam estimate, solid section] |
| slice | OK | 1h30m, 87.5 g (0.20mm Standard @BBL H2C + Bambu PLA Matte @BBL H2C) |
| cost | WARN | cost: ~88 g, 90 min, ~EUR 1.92; first print risk: HIGH; print a small prototype coupon of the critical features first |

## Files

- **stl**: `eyeglass-holder.stl`
- **step**: `eyeglass-holder.step`
- **print**: `eyeglass-holder.3mf`
- **preview**: `preview.png`
