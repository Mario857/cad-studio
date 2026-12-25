# control-knob — PASS (2 warn)

ready to print: no — spec, probe (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 3.61 cm3, bbox 19x19x18 mm, 1 body, 21706 tris |
| status | OK | draft |
| walls | OK | thinnest ~0.74 mm (p2), median 6.57 mm |
| spec | WARN | docstring lacks Risks; no dimension is tagged MEASURED/STANDARD/DESIGN/UNVERIFIED |
| probe | WARN | has screw/pin holes but no META probes: nothing proves they are open; add one `hole` (insert: `blind`, keyhole: `slot`) probe per screw |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (180, 0, 0): support 0.3 cm2, overhang 0.9 cm2, contact 1.7 cm2, h 18 mm |
| support | OK | supports off, brim on |
| strength | SKIP | nobody said what this part carries: declare META force/loads with root=, or write a `Loads:` line in the docstring ("Loads: none" is an answer) |
| slice | OK | 57m, 7.0 g (0.12mm High Quality @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | OK | cost: ~7 g, 57 min, ~EUR 0.15; first print risk: MEDIUM |

## Files

- **stl**: `control-knob.stl`
- **step**: `control-knob.step`
- **print**: `control-knob.3mf`
- **preview**: `preview.png`
