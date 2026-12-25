# bottle-drip-spike — PASS (3 warn)

ready to print: no — spec, probe (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 32.12 cm3, bbox 91.2x34.4x151.4 mm, 5 body, 13718 tris |
| status | OK | draft |
| walls | OK | thinnest ~1.20 mm (p2), median 4.76 mm |
| spec | WARN | docstring lacks Risks; no dimension is tagged MEASURED/STANDARD/DESIGN/UNVERIFIED |
| fit | OK | 5 parts print separately, all > 0.2 mm apart |
| probe | WARN | has screw/pin holes but no META probes: nothing proves they are open; add one `hole` (insert: `blind`, keyhole: `slot`) probe per screw |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (180, 0, 0): support 0.1 cm2, overhang 1.6 cm2, contact 6.2 cm2, h 151 mm |
| support | OK | supports off, brim on |
| strength | SKIP | nobody said what this part carries: declare META force/loads with root=, or write a `Loads:` line in the docstring ("Loads: none" is an answer) |
| slice | OK | 4h16m, 63.6 g (0.20mm Standard @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | WARN | cost: ~64 g, 256 min, ~EUR 1.40; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `bottle-drip-spike.stl`
- **step**: `bottle-drip-spike.step`
- **print**: `bottle-drip-spike.3mf`
- **preview**: `preview.png`
