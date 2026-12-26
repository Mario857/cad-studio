# kitchen/paper-towel-holder — PASS (5 warn)

ready to print: no — spec, probe, assembled (audit v6)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 207.71 cm3, bbox 28x174x297 mm, 3 body, 2260 tris |
| status | OK | draft |
| walls | OK | thinnest ~3.72 mm (p2), median 8.69 mm |
| spec | WARN | docstring lacks Risks; no dimension is tagged MEASURED/STANDARD/DESIGN/UNVERIFIED |
| fit | OK | 3 parts print separately, all > 0.2 mm apart |
| probe | WARN | has screw/pin holes but no META probes: nothing proves they are open; add one `hole` (insert: `blind`, keyhole: `slot`) probe per screw |
| assembled | WARN | 3 parts and no use pose: add assembled() (docs/kits.md), or loose_set=True if they are never joined |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 90, 0): support 0.9 cm2, overhang 68.4 cm2, contact 95.4 cm2, h 28 mm |
| support | WARN | supports off, brim on; 0.9 cm2 left unsupported: 2 mm wide stub undersides and 5 mm hole roofs |
| strength | OK | ~0.3 MPa peak vs 38 MPa XY (along layers), safety factor ~146.0 near [-0.0, -10.5, 19.5] [rough beam estimate, solid section] — too high to mean much: declare root= on the load to check the section that carries it |
| slice | OK | 4h31m, 148.7 g (0.20mm Standard @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | WARN | cost: ~149 g, 271 min, ~EUR 3.27; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `paper-towel-holder.stl`
- **step**: `paper-towel-holder.step`
- **print**: `paper-towel-holder.3mf`
- **preview**: `preview.png`
