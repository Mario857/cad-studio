# curtain-rod-hook — PASS (2 warn)

ready to print: no — spec, probe (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 5.75 cm3, bbox 20.6x15x62 mm, 1 body, 2580 tris |
| status | OK | draft |
| walls | OK | thinnest ~2.33 mm (p2), median 5.6 mm |
| spec | WARN | docstring lacks Risks; no dimension is tagged MEASURED/STANDARD/DESIGN/UNVERIFIED |
| probe | WARN | has screw/pin holes but no META probes: nothing proves they are open; add one `hole` (insert: `blind`, keyhole: `slot`) probe per screw |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (90, 0, 0): support 0.0 cm2, overhang 0.3 cm2, contact 3.3 cm2, h 15 mm |
| support | OK | supports off, brim off |
| strength | OK | ~1.2 MPa peak vs 45 MPa XY (along layers), safety factor ~38.7 near [1.9, -0.0, 61.0] [rough beam estimate, solid section] |
| slice | OK | 25m, 12.4 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | OK | cost: ~12 g, 25 min, ~EUR 0.27; first print risk: MEDIUM |

## Files

- **stl**: `curtain-rod-hook.stl`
- **step**: `curtain-rod-hook.step`
- **print**: `curtain-rod-hook.3mf`
- **preview**: `preview.png`
