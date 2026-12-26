# home/furniture-glide — PASS (3 warn)

ready to print: no — spec, strength (audit v6)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 5.45 cm3, bbox 35x35x16 mm, 1 body, 4868 tris |
| status | OK | draft |
| walls | OK | thinnest ~2.00 mm (p2), median 3.13 mm |
| spec | WARN | docstring lacks Risks; no dimension is tagged MEASURED/STANDARD/DESIGN/UNVERIFIED |
| probe | SKIP | no META probes declared |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | as modeled: support 6.3 cm2, overhang 6.3 cm2, contact 2.8 cm2, h 16 mm [next: +X down 98.0; +Y down 98.0] |
| support | WARN | supports ON (tree), brim on for 6.3 cm2, from the bed only — redesign (chamfers <=45 deg, teardrops) to avoid |
| strength | WARN | nobody said what this part carries: declare META force/loads with root=, or write a `Loads:` line in the docstring ("Loads: none" is an answer) |
| slice | OK | 55m, 20.9 g (0.20mm Standard @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | OK | cost: ~21 g, 55 min, ~EUR 0.46; first print risk: MEDIUM |

## Files

- **stl**: `furniture-glide.stl`
- **step**: `furniture-glide.step`
- **print**: `furniture-glide.3mf`
- **preview**: `preview.png`
