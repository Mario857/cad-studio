# bed-slat-holder — PASS (4 warn)

ready to print: no — spec, probe, strength (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 23.79 cm3, bbox 104x41x14 mm, 1 body, 2212 tris |
| status | OK | draft |
| walls | OK | thinnest ~4.35 mm (p2), median 6.55 mm |
| spec | WARN | docstring lacks Risks; no dimension is tagged MEASURED/STANDARD/DESIGN/UNVERIFIED |
| probe | WARN | has screw/pin holes but no META probes: nothing proves they are open; add one `hole` (insert: `blind`, keyhole: `slot`) probe per screw |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 0, 0): support 0.0 cm2, overhang 0.8 cm2, contact 31.0 cm2, h 14 mm |
| support | OK | supports off, brim off |
| strength | WARN | ~16.3 MPa peak vs 38 MPa XY (along layers), safety factor ~2.3 near [0.0, 6.7, 3.6] [rough beam estimate, solid section] — a guess at where it breaks: declare root= on the load, or justify by hand calculation |
| slice | OK | 2h15m, 74.3 g (0.20mm Standard @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | WARN | cost: ~74 g, 135 min, ~EUR 1.63; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `bed-slat-holder.stl`
- **step**: `bed-slat-holder.step`
- **print**: `bed-slat-holder.3mf`
- **preview**: `preview.png`
