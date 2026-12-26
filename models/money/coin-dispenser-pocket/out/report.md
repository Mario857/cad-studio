# money/coin-dispenser-pocket — PASS (4 warn)

ready to print: no — spec, strength (audit v6)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 24.36 cm3, bbox 55x37.5x23.2 mm, 1 body, 9510 tris |
| status | OK | draft |
| walls | OK | thinnest ~1.14 mm (p2), median 8.32 mm |
| spec | WARN | docstring lacks Risks; no dimension is tagged MEASURED/STANDARD/DESIGN/UNVERIFIED |
| probe | SKIP | no META probes declared |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 0, 0): support 2.1 cm2, overhang 2.4 cm2, contact 16.6 cm2, h 23 mm |
| support | WARN | supports ON (tree), brim off for 2.1 cm2 — redesign (chamfers <=45 deg, teardrops) to avoid |
| strength | WARN | the docstring states a load (`Loads:`) that nothing checks: declare it as META force/loads with root=, or start the line with "none" if the part carries nothing |
| slice | OK | 1h12m, 12.8 g (0.12mm High Quality @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | WARN | cost: ~13 g, 72 min, ~EUR 0.28; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `coin-dispenser-pocket.stl`
- **step**: `coin-dispenser-pocket.step`
- **print**: `coin-dispenser-pocket.3mf`
- **preview**: `preview.png`
