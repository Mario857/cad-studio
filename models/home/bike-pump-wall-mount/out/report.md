# bike-pump-wall-mount — PASS (2 warn)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | WARN | 14.4 cm3, bbox 62x15x30 mm, 2 body, 24 tris — 2 bodies but build() declares 1 part: smallest is 7200.0 mm3 at (-23.0, 10.0, 64.5); stray solid / missing union, or return a list if they are separate parts |
| status | OK | draft |
| walls | OK | thinnest ~15.00 mm (p2), median 16.0 mm |
| spec | WARN | 2 UNVERIFIED dim(s): print a fit gauge/coupon first, ask user to confirm |
| fit | OK | 2 parts print separately, all > 0.2 mm apart |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | +Y down: support 0.0 cm2, overhang 0.0 cm2, contact 9.6 cm2, h 15 mm [next: -Y down -2.3; as modeled -0.7] |
| support | OK | supports off, brim off |
| strength | OK | ~3.5 MPa peak vs 45 MPa XY (along layers), safety factor ~12.7 near [-0.0, 16.4, 79.0] [rough beam estimate, solid section] |
| slice | OK | 17m, 6.7 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | OK | cost: ~7 g, 17 min, ~EUR 0.15; first print risk: MEDIUM |

## Files

- **stl**: `bike-pump-wall-mount.stl`
- **step**: `bike-pump-wall-mount.step`
- **print**: `bike-pump-wall-mount.3mf`
- **preview**: `preview.png`
