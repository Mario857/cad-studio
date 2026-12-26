# music/tambourine — PASS (5 warn)

ready to print: no — spec, probe, strength (audit v6)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 184.72 cm3, bbox 200x200x49.6 mm, 1 body, 21324 tris |
| status | OK | draft |
| walls | OK | thinnest ~2.10 mm (p2), median 10.0 mm |
| spec | WARN | docstring lacks Risks; no dimension is tagged MEASURED/STANDARD/DESIGN/UNVERIFIED |
| probe | WARN | has screw/pin holes but no META probes: nothing proves they are open; add one `hole` (insert: `blind`, keyhole: `slot`) probe per screw |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 0, 0): support 1.6 cm2, overhang 39.0 cm2, contact 52.5 cm2, h 50 mm |
| support | WARN | supports off, brim off; 1.6 cm2 left unsupported: 5.5 mm bridges over the nut traps, flat so the nut seats |
| strength | WARN | nobody said what this part carries: declare META force/loads with root=, or write a `Loads:` line in the docstring ("Loads: none" is an answer) |
| slice | OK | 4h52m, 123.6 g (Guitar Core ABS+ 0.20mm @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | WARN | cost: ~124 g, 292 min, ~EUR 2.72; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `tambourine.stl`
- **step**: `tambourine.step`
- **print**: `tambourine.3mf`
- **preview**: `preview.png`
