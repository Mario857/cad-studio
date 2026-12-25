# price-tag-holder — PASS (2 warn)

ready to print: no — spec (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 15.84 cm3, bbox 63x29.8x44 mm, 1 body, 108 tris |
| status | OK | draft |
| walls | OK | thinnest ~1.50 mm (p2), median 4.5 mm |
| spec | WARN | docstring lacks Risks; no dimension is tagged MEASURED/STANDARD/DESIGN/UNVERIFIED |
| probe | SKIP | no META probes declared |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 90, 0): support 0.0 cm2, overhang 0.0 cm2, contact 3.3 cm2, h 63 mm |
| support | OK | supports off, brim on |
| strength | SKIP | nobody said what this part carries: declare META force/loads with root=, or write a `Loads:` line in the docstring ("Loads: none" is an answer) |
| slice | OK | 13h08m, 140.1 g (0.12mm High Quality @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | WARN | cost: ~140 g, 788 min, ~EUR 3.08; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `price-tag-holder.stl`
- **step**: `price-tag-holder.step`
- **print**: `price-tag-holder.3mf`
- **preview**: `preview.png`
