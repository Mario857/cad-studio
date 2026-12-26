# pet/cat-scratcher-frame — PASS (4 warn)

ready to print: no — spec, strength (audit v6)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 218.82 cm3, bbox 143x315.5x75.4 mm, 1 body, 27356 tris |
| status | OK | draft |
| walls | OK | thinnest ~3.00 mm (p2), median 6.0 mm |
| spec | WARN | docstring lacks Risks; no dimension is tagged MEASURED/STANDARD/DESIGN/UNVERIFIED |
| probe | SKIP | no META probes declared |
| use | OK | tips at 50.7 deg toward +X incl. 4000 g load (COM margin 71.1 mm) |
| orient | OK | fixed rot (0, 0, 0): support 5.6 cm2, overhang 11.0 cm2, contact 45.0 cm2, h 75 mm |
| support | WARN | supports off, brim on; 5.6 cm2 left unsupported: 12.7 mm bridges over the foot recesses |
| strength | WARN | ~18.4 MPa peak vs 38 MPa XY (along layers), safety factor ~2.1 near [0.0, 159.6, 2.7] [rough beam estimate, solid section] — a guess at where it breaks: declare root= on the load, or justify by hand calculation |
| slice | OK | 6h02m, 212.5 g (0.20mm Standard @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | WARN | cost: ~212 g, 362 min, ~EUR 4.67; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `cat-scratcher-frame.stl`
- **step**: `cat-scratcher-frame.step`
- **print**: `cat-scratcher-frame.3mf`
- **preview**: `preview.png`
