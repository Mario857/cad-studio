# money/savings-column — PASS (5 warn)

ready to print: no — spec, assembled, strength (audit v6)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 961.88 cm3, bbox 150x202.4x300 mm, 5 body, 203344 tris |
| status | OK | draft |
| walls | OK | thinnest ~2.09 mm (p2), median 6.89 mm |
| spec | WARN | docstring lacks Risks; no dimension is tagged MEASURED/STANDARD/DESIGN/UNVERIFIED |
| fit | OK | 5 parts print separately, all > 0.2 mm apart |
| probe | SKIP | no META probes declared |
| assembled | WARN | 5 parts and no use pose: add assembled() (docs/kits.md), or loose_set=True if they are never joined |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | as modeled: support 6.0 cm2, overhang 30.4 cm2, contact 203.0 cm2, h 300 mm [next: +Y down 104398.7; top down 111961.5] |
| support | WARN | supports off, brim on; 6.0 cm2 left unsupported: undersides of raised digits, 0.6 mm, and 3.4 mm cap-slot bridges |
| strength | WARN | nobody said what this part carries: declare META force/loads with root=, or write a `Loads:` line in the docstring ("Loads: none" is an answer) |
| slice | OK | 13h44m, 418.6 g (0.20mm Standard @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | WARN | cost: ~419 g, 824 min, ~EUR 9.21; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `savings-column.stl`
- **step**: `savings-column.step`
- **print**: `savings-column.3mf`
- **preview**: `preview.png`
