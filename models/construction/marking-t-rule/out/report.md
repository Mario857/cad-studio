# construction/marking-t-rule — PASS (1 warn)

ready to print: yes (audit v6)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 20.49 cm3, bbox 170x72x8.6 mm, 1 body, 141714 tris |
| status | OK | draft |
| walls | OK | thinnest ~1.84 mm (p2), median 2.6 mm |
| spec | OK | no UNVERIFIED dims, assumptions+risks stated |
| probe | SKIP | no META probes declared |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (180, 0, 0): support 2.5 cm2, overhang 2.6 cm2, contact 47.2 cm2, h 9 mm |
| support | WARN | supports off, brim off; 2.5 cm2 left unsupported: 0.6 mm deep digits on the bed face, strokes under 1.5 mm; supports would fuse in |
| strength | OK | ~14.8 MPa peak vs 45 MPa XY (along layers), safety factor ~3.0 near [5.1, 0.9, 7.2] [rough beam estimate, solid section] |
| slice | OK | 57m, 17.8 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | OK | cost: ~18 g, 57 min, ~EUR 0.39; first print risk: MEDIUM |

## Files

- **stl**: `marking-t-rule.stl`
- **step**: `marking-t-rule.step`
- **print**: `marking-t-rule.3mf`
- **preview**: `preview.png`
