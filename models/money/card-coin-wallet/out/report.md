# money/card-coin-wallet — PASS (6 warn)

ready to print: no — spec, assembled, strength (audit v6)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 25.42 cm3, bbox 87.4x119.9x11.5 mm, 2 body, 4694 tris |
| status | OK | draft |
| walls | WARN | thinnest ~1.20 mm (p2), median 1.54 mm; 95.0% of surface < 1.2 mm near [43.7, -8.9, 4.7] |
| spec | WARN | docstring lacks Risks; no dimension is tagged MEASURED/STANDARD/DESIGN/UNVERIFIED |
| fit | OK | 2 parts print separately, all > 0.2 mm apart |
| probe | SKIP | no META probes declared |
| assembled | WARN | 2 parts and no use pose: add assembled() (docs/kits.md), or loose_set=True if they are never joined |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, -90, 0): support 4.0 cm2, overhang 4.2 cm2, contact 5.1 cm2, h 87 mm |
| support | WARN | supports off, brim on; 4.0 cm2 left unsupported: 4.4 mm and 2.7 mm bridges at the closed tunnel ends, out of reach; wobbly on bed (tips at 5 deg) |
| strength | WARN | nobody said what this part carries: declare META force/loads with root=, or write a `Loads:` line in the docstring ("Loads: none" is an answer) |
| slice | OK | 3h03m, 25.6 g (0.12mm High Quality @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | WARN | cost: ~26 g, 183 min, ~EUR 0.56; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `card-coin-wallet.stl`
- **step**: `card-coin-wallet.step`
- **print**: `card-coin-wallet.3mf`
- **preview**: `preview.png`
