# music/soprano-ukulele — PASS (6 warn)

ready to print: no — spec, probe, assembled, strength (audit v6)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 896.16 cm3, bbox 224x315.5x240 mm, 4 body, 10408 tris |
| status | OK | draft |
| walls | OK | thinnest ~2.96 mm (p2), median 13.0 mm |
| spec | WARN | docstring lacks Risks; no dimension is tagged MEASURED/STANDARD/DESIGN/UNVERIFIED |
| fit | OK | 4 parts print separately, all > 0.2 mm apart |
| probe | WARN | has screw/pin holes but no META probes: nothing proves they are open; add one `hole` (insert: `blind`, keyhole: `slot`) probe per screw |
| assembled | WARN | 4 parts and no use pose: add assembled() (docs/kits.md), or loose_set=True if they are never joined |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 0, 0): support 1.1 cm2, overhang 55.5 cm2, contact 167.9 cm2, h 240 mm |
| support | WARN | supports off, brim on; 1.1 cm2 left unsupported: bridges up to 7 mm over nut traps and screw seats |
| strength | WARN | ~33296.8 MPa peak vs 38 MPa XY (along layers), safety factor ~0.0 near [22.8, 62.4, 8.5] [rough beam estimate, solid section] — a guess at where it breaks: declare root= on the load, or justify by hand calculation |
| slice | OK | 16h19m, 478.6 g (Guitar Core ABS+ 0.20mm @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | WARN | cost: ~479 g, 979 min, ~EUR 10.53; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `soprano-ukulele.stl`
- **step**: `soprano-ukulele.step`
- **print**: `soprano-ukulele.3mf`
- **preview**: `preview.png`
