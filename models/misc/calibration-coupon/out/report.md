# calibration-coupon — PASS (4 warn)

ready to print: no — spec, strength (audit v6)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 7.68 cm3, bbox 72x64.5x5.2 mm, 1 body, 21282 tris |
| status | OK | draft |
| walls | WARN | thinnest ~0.80 mm (p2), median 1.2 mm; 79.6% of surface < 1.2 mm near [23.5, 0.5, 0.0] |
| spec | WARN | docstring lacks Risks |
| probe | SKIP | no META probes declared |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 0, 0): support 3.0 cm2, overhang 3.6 cm2, contact 43.2 cm2, h 5 mm |
| support | WARN | supports off, brim off; 3.0 cm2 left unsupported: overhangs and bridges are what is tested |
| strength | WARN | nobody said what this part carries: declare META force/loads with root=, or write a `Loads:` line in the docstring ("Loads: none" is an answer) |
| slice | OK | 16m, 9.0 g (0.24mm Standard @BBL H2C + Bambu PLA Basic @BBL H2C) |
| cost | OK | cost: ~9 g, 16 min, ~EUR 0.18; first print risk: MEDIUM |

## Files

- **stl**: `calibration-coupon.stl`
- **step**: `calibration-coupon.step`
- **print**: `calibration-coupon.3mf`
- **preview**: `preview.png`
