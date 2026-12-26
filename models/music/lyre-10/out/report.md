# music/lyre-10 — PASS (5 warn)

ready to print: no — spec, probe, strength (audit v6)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 865.5 cm3, bbox 270x84x270 mm, 1 body, 7708 tris |
| status | OK | draft |
| walls | OK | thinnest ~3.00 mm (p2), median 23.0 mm |
| spec | WARN | docstring lacks Risks; no dimension is tagged MEASURED/STANDARD/DESIGN/UNVERIFIED |
| probe | WARN | has screw/pin holes but no META probes: nothing proves they are open; add one `hole` (insert: `blind`, keyhole: `slot`) probe per screw |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (90, 0, 0): support 1.3 cm2, overhang 3.7 cm2, contact 574.3 cm2, h 84 mm |
| support | WARN | supports off, brim on; 1.3 cm2 left unsupported: bridges up to 9 mm over nut traps and dowel holes |
| strength | WARN | ~63.4 MPa peak vs 38 MPa XY (along layers), safety factor ~0.6 near [260.9, 27.9, 3.0] [rough beam estimate, solid section] — a guess at where it breaks: declare root= on the load, or justify by hand calculation |
| slice | OK | 16h46m, 502.1 g (Guitar Core ABS+ 0.20mm @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | WARN | cost: ~502 g, 1006 min, ~EUR 11.05; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `lyre-10.stl`
- **step**: `lyre-10.step`
- **print**: `lyre-10.3mf`
- **preview**: `preview.png`
