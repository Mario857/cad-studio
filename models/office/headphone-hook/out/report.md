# office/headphone-hook — PASS (3 warn)

ready to print: no — spec, probe (audit v6)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 32.0 cm3, bbox 70x30x50 mm, 1 body, 4588 tris |
| status | OK | draft |
| walls | OK | thinnest ~6.00 mm (p2), median 8.35 mm |
| spec | WARN | docstring lacks Risks; no dimension is tagged MEASURED/STANDARD/DESIGN/UNVERIFIED |
| probe | WARN | has screw/pin holes but no META probes: nothing proves they are open; add one `hole` (insert: `blind`, keyhole: `slot`) probe per screw |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (90, 0, 0): support 0.8 cm2, overhang 1.8 cm2, contact 7.6 cm2, h 30 mm |
| support | WARN | supports off, brim off; 0.8 cm2 left unsupported: 5 mm bridges over the screw and driver holes |
| strength | OK | ~1.0 MPa peak vs 50 MPa XY (along layers), safety factor ~49.8 near [67.5, 0.0, 49.0] [rough beam estimate, solid section] |
| slice | OK | 42m, 30.0 g (0.20mm Standard @BBL H2C + Bambu PLA Basic @BBL H2C) |
| cost | OK | cost: ~30 g, 42 min, ~EUR 0.60; first print risk: MEDIUM |

## Files

- **stl**: `headphone-hook.stl`
- **step**: `headphone-hook.step`
- **print**: `headphone-hook.3mf`
- **preview**: `preview.png`
