# socket-box-jig — PASS (1 warn)

ready to print: no — spec (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 26.72 cm3, bbox 232x30x4 mm, 1 body, 4644 tris |
| status | OK | draft |
| walls | OK | thinnest ~3.83 mm (p2), median 4.0 mm |
| spec | WARN | 1 UNVERIFIED dim(s): print a fit gauge/coupon first, ask user to confirm |
| probe | OK | 17 passed: wall pin, wall pin, marking hole 1, device screw, box 1, device screw, box 1, V notch, box 1, ... |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 0, 0): support 0.0 cm2, overhang 0.1 cm2, contact 64.9 cm2, h 4 mm |
| support | OK | supports off, brim off |
| strength | SKIP | see `Loads:` in the docstring |
| slice | OK | 29m, 18.8 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | OK | cost: ~19 g, 29 min, ~EUR 0.41; first print risk: MEDIUM |

## Files

- **stl**: `socket-box-jig.stl`
- **step**: `socket-box-jig.step`
- **print**: `socket-box-jig.3mf`
- **preview**: `preview.png`
