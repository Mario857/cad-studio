# trash-bag-holder — PASS (3 warn)

ready to print: no — spec, strength (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 33.64 cm3, bbox 12x143.5x93.5 mm, 1 body, 366 tris |
| status | OK | draft |
| walls | OK | thinnest ~3.50 mm (p2), median 12.0 mm |
| spec | WARN | docstring lacks Risks; no dimension is tagged MEASURED/STANDARD/DESIGN/UNVERIFIED |
| probe | SKIP | no META probes declared |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 90, 0): support 0.0 cm2, overhang 0.9 cm2, contact 25.8 cm2, h 12 mm |
| support | OK | supports off, brim off |
| strength | WARN | ~118.4 MPa peak vs 38 MPa XY (along layers), safety factor ~0.3 near [-15.6, -22.3, 2.1] [rough beam estimate, solid section] — a guess at where it breaks: declare root= on the load, or justify by hand calculation |
| slice | OK | 1h22m, 47.1 g (0.20mm Standard @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | WARN | cost: ~47 g, 82 min, ~EUR 1.04; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `trash-bag-holder.stl`
- **step**: `trash-bag-holder.step`
- **print**: `trash-bag-holder.3mf`
- **preview**: `preview.png`
