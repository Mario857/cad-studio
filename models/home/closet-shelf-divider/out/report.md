# closet-shelf-divider — PASS (2 warn)

ready to print: no — spec (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 140.47 cm3, bbox 40x134x222.3 mm, 1 body, 228 tris |
| status | OK | draft |
| walls | OK | thinnest ~3.00 mm (p2), median 5.28 mm |
| spec | WARN | docstring lacks Risks; no dimension is tagged MEASURED/STANDARD/DESIGN/UNVERIFIED |
| probe | SKIP | no META probes declared |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, -90, 0): support 0.0 cm2, overhang 0.9 cm2, contact 258.8 cm2, h 40 mm |
| support | OK | supports off, brim off |
| strength | SKIP | nobody said what this part carries: declare META force/loads with root=, or write a `Loads:` line in the docstring ("Loads: none" is an answer) |
| slice | OK | 4h18m, 152.6 g (0.20mm Standard @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | WARN | cost: ~153 g, 258 min, ~EUR 3.36; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `closet-shelf-divider.stl`
- **step**: `closet-shelf-divider.step`
- **print**: `closet-shelf-divider.3mf`
- **preview**: `preview.png`
