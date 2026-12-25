# wall-mixer-jig — PASS

ready to print: yes (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 22.63 cm3, bbox 190x9x40 mm, 1 body, 6306 tris |
| status | OK | draft |
| walls | OK | thinnest ~1.09 mm (p2), median 4.0 mm |
| spec | OK | no UNVERIFIED dims, assumptions+risks stated |
| probe | OK | 8 passed: G1/2 eye left, G1/2 eye right, V notch left eye top, V notch left eye bottom, V notch tap axis top, V notch tap axis bottom, ... |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (-90, 0, 0): support 0.0 cm2, overhang 0.8 cm2, contact 63.4 cm2, h 9 mm |
| support | OK | supports off, brim off |
| strength | SKIP | see `Loads:` in the docstring |
| slice | OK | 34m, 21.2 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | OK | cost: ~21 g, 34 min, ~EUR 0.47; first print risk: MEDIUM |

## Files

- **stl**: `wall-mixer-jig.stl`
- **step**: `wall-mixer-jig.step`
- **print**: `wall-mixer-jig.3mf`
- **preview**: `preview.png`
