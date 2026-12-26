# garden/rain-gauge — PASS (6 warn)

ready to print: no — spec, probe, assembled, strength (audit v6)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 240.32 cm3, bbox 221x163.4x238 mm, 3 body, 43306 tris |
| status | OK | draft |
| walls | OK | thinnest ~2.26 mm (p2), median 2.43 mm |
| spec | WARN | docstring lacks Risks; no dimension is tagged MEASURED/STANDARD/DESIGN/UNVERIFIED |
| fit | OK | 3 parts print separately, all > 0.2 mm apart |
| probe | WARN | has screw/pin holes but no META probes: nothing proves they are open; add one `hole` (insert: `blind`, keyhole: `slot`) probe per screw |
| assembled | WARN | 3 parts and no use pose: add assembled() (docs/kits.md), or loose_set=True if they are never joined |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 0, 0): support 0.8 cm2, overhang 5.4 cm2, contact 87.9 cm2, h 238 mm |
| support | WARN | supports off, brim off; 0.8 cm2 left unsupported: undersides of raised digits, 0.65 mm |
| strength | WARN | nobody said what this part carries: declare META force/loads with root=, or write a `Loads:` line in the docstring ("Loads: none" is an answer) |
| slice | OK | 7h00m, 133.0 g (0.20mm Standard @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | WARN | cost: ~133 g, 420 min, ~EUR 2.93; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `rain-gauge.stl`
- **step**: `rain-gauge.step`
- **print**: `rain-gauge.3mf`
- **preview**: `preview.png`
