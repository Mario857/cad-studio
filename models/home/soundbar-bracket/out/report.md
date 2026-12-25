# soundbar-bracket — PASS (3 warn)

ready to print: no — spec, probe (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 80.83 cm3, bbox 30x103x110 mm, 1 body, 1426 tris |
| status | OK | draft |
| walls | OK | thinnest ~6.00 mm (p2), median 7.27 mm |
| spec | WARN | docstring lacks Assumptions + Risks; no dimension is tagged MEASURED/STANDARD/DESIGN/UNVERIFIED |
| probe | WARN | has screw/pin holes but no META probes: nothing proves they are open; add one `hole` (insert: `blind`, keyhole: `slot`) probe per screw |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 90, 0): support 0.2 cm2, overhang 1.4 cm2, contact 25.5 cm2, h 30 mm |
| support | OK | supports off, brim off |
| strength | OK | ~10.4 MPa peak vs 38 MPa XY (along layers), safety factor ~3.6 near [-0.0, 1.6, 1.5] [rough beam estimate, solid section] |
| slice | OK | 2h43m, 96.8 g (0.20mm Standard @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | WARN | cost: ~97 g, 163 min, ~EUR 2.13; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `soundbar-bracket.stl`
- **step**: `soundbar-bracket.step`
- **print**: `soundbar-bracket.3mf`
- **preview**: `preview.png`
