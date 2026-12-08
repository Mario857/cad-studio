# kitchen-scissors-wall-mount — PASS (2 warn)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 127.9 cm3, bbox 80x16x100 mm, 1 body, 244 tris |
| status | OK | draft |
| walls | OK | thinnest ~0.05 mm (p2), median 7.62 mm |
| spec | WARN | 2 UNVERIFIED dim(s): print a fit gauge/coupon first, ask user to confirm |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | +Y down: support 0.0 cm2, overhang 0.6 cm2, contact 79.2 cm2, h 16 mm [next: -Y down -2.2; +X down -0.6] |
| support | OK | supports off, brim off |
| strength | SKIP | no META force/loads declared |
| slice | OK | 41m, 43.1 g (0.20mm Standard @BBL H2C + Bambu PLA Basic @BBL H2C) |
| cost | WARN | cost: ~43 g, 41 min, ~EUR 0.86; first print risk: HIGH; print a small prototype coupon of the critical features first |

## Files

- **stl**: `kitchen-scissors-wall-mount.stl`
- **step**: `kitchen-scissors-wall-mount.step`
- **print**: `kitchen-scissors-wall-mount.3mf`
- **preview**: `preview.png`
