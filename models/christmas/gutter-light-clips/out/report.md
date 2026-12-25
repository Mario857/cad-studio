# gutter-light-clips — PASS (2 warn)

ready to print: no — spec (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 2.91 cm3, bbox 63x10x30 mm, 2 body, 1060 tris |
| status | OK | draft |
| walls | OK | thinnest ~1.80 mm (p2), median 10.0 mm |
| spec | WARN | docstring lacks Risks; no dimension is tagged MEASURED/STANDARD/DESIGN/UNVERIFIED |
| fit | OK | 2 parts print separately, all > 0.2 mm apart |
| probe | SKIP | no META probes declared |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (90, 0, 0): support 0.0 cm2, overhang 0.0 cm2, contact 2.9 cm2, h 10 mm |
| support | OK | supports off, brim on |
| strength | SKIP | nobody said what this part carries: declare META force/loads with root=, or write a `Loads:` line in the docstring ("Loads: none" is an answer) |
| slice | OK | 1h28m, 27.9 g (0.20mm Standard @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | WARN | cost: ~28 g, 88 min, ~EUR 0.61; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `gutter-light-clips.stl`
- **step**: `gutter-light-clips.step`
- **print**: `gutter-light-clips.3mf`
- **preview**: `preview.png`
