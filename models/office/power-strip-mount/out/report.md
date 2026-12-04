# power-strip-mount — PASS (2 warn)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 39.45 cm3, bbox 58.5x90x48 mm, 1 body, 1240 tris |
| status | OK | draft |
| walls | OK | thinnest ~3.00 mm (p2), median 6.0 mm |
| spec | WARN | 2 UNVERIFIED dim(s): print a fit gauge/coupon first, ask user to confirm |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | as modeled: support 2.0 cm2, overhang 2.7 cm2, contact 43.8 cm2, h 48 mm [next: +Y down 32.5; -Y down 32.5] |
| support | WARN | supports ON (tree), brim off for 2.0 cm2 — redesign (chamfers <=45 deg, teardrops) to avoid |
| strength | OK | ~0.6 MPa peak vs 25 MPa Z (across layers), safety factor ~39.5 near [-23.0, -0.0, 47.0] [rough beam estimate, solid section] |
| slice | OK | 48m, 37.5 g (0.20mm Standard @BBL H2C + Bambu PLA Basic @BBL H2C) |
| cost | OK | cost: ~38 g, 48 min, ~EUR 0.75; first print risk: MEDIUM |

## Files

- **stl**: `power-strip-mount.stl`
- **step**: `power-strip-mount.step`
- **print**: `power-strip-mount.3mf`
- **preview**: `preview.png`
