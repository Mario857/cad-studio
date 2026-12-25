# raised-bed-corner — PASS (3 warn)

ready to print: no — spec, probe (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 154.67 cm3, bbox 76x76x295 mm, 1 body, 4488 tris |
| status | OK | draft |
| walls | OK | thinnest ~5.90 mm (p2), median 8.11 mm |
| spec | WARN | docstring lacks Risks; no dimension is tagged MEASURED/STANDARD/DESIGN/UNVERIFIED |
| probe | WARN | has screw/pin holes but no META probes: nothing proves they are open; add one `hole` (insert: `blind`, keyhole: `slot`) probe per screw |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (180, 0, 0): support 0.3 cm2, overhang 2.1 cm2, contact 7.6 cm2, h 295 mm |
| support | OK | supports off, brim on |
| strength | SKIP | see `Loads:` in the docstring |
| slice | OK | 16h16m, 485.4 g (0.20mm Standard @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | WARN | cost: ~485 g, 976 min, ~EUR 10.68; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `raised-bed-corner.stl`
- **step**: `raised-bed-corner.step`
- **print**: `raised-bed-corner.3mf`
- **preview**: `preview.png`
