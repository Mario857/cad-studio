# wine-bottle-wall-rack — PASS (4 warn)

ready to print: no — spec, probe, strength (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 96.37 cm3, bbox 38x105x270 mm, 1 body, 3904 tris |
| status | OK | draft |
| walls | OK | thinnest ~3.97 mm (p2), median 6.39 mm |
| spec | WARN | docstring lacks Risks; no dimension is tagged MEASURED/STANDARD/DESIGN/UNVERIFIED |
| probe | WARN | has screw/pin holes but no META probes: nothing proves they are open; add one `hole` (insert: `blind`, keyhole: `slot`) probe per screw |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 90, 0): support 0.0 cm2, overhang 1.9 cm2, contact 84.6 cm2, h 38 mm |
| support | OK | supports off, brim off |
| strength | WARN | ~24.8 MPa peak vs 38 MPa XY (along layers), safety factor ~1.5 near [-34.5, 1.0, 1.7] [rough beam estimate, solid section] — a guess at where it breaks: declare root= on the load, or justify by hand calculation |
| slice | OK | 4h35m, 152.4 g (0.20mm Standard @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | WARN | cost: ~152 g, 275 min, ~EUR 3.35; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `wine-bottle-wall-rack.stl`
- **step**: `wine-bottle-wall-rack.step`
- **print**: `wine-bottle-wall-rack.3mf`
- **preview**: `preview.png`
