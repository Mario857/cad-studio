# outdoor/first-aid-case — PASS (6 warn)

ready to print: no — spec, probe, assembled, strength (audit v6)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 89.25 cm3, bbox 136.2x296.6x35.6 mm, 4 body, 7716 tris |
| status | OK | draft |
| walls | OK | thinnest ~1.20 mm (p2), median 2.3 mm |
| spec | WARN | docstring lacks Risks; no dimension is tagged MEASURED/STANDARD/DESIGN/UNVERIFIED |
| fit | OK | 4 parts print separately, all > 0.2 mm apart |
| probe | WARN | has screw/pin holes but no META probes: nothing proves they are open; add one `hole` (insert: `blind`, keyhole: `slot`) probe per screw |
| assembled | WARN | 4 parts and no use pose: add assembled() (docs/kits.md), or loose_set=True if they are never joined |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 0, 0): support 0.6 cm2, overhang 5.2 cm2, contact 222.3 cm2, h 36 mm |
| support | WARN | supports off, brim off; 0.6 cm2 left unsupported: 1.2 mm latch ledges; 5 region(s) start in mid-air with supports off, first at bed (50, 49, 26) |
| strength | WARN | nobody said what this part carries: declare META force/loads with root=, or write a `Loads:` line in the docstring ("Loads: none" is an answer) |
| slice | OK | 2h25m, 77.3 g (0.20mm Standard @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | WARN | cost: ~77 g, 145 min, ~EUR 1.70; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `first-aid-case.stl`
- **step**: `first-aid-case.step`
- **print**: `first-aid-case.3mf`
- **preview**: `preview.png`
