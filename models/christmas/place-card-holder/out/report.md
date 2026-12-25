# place-card-holder — PASS (2 warn)

ready to print: no — spec (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 15.25 cm3, bbox 60.9x57.9x12 mm, 1 body, 100 tris |
| status | OK | draft |
| walls | OK | thinnest ~1.64 mm (p2), median 12.0 mm |
| spec | WARN | docstring lacks Risks; no dimension is tagged MEASURED/STANDARD/DESIGN/UNVERIFIED |
| probe | SKIP | no META probes declared |
| use | OK | tips at 70.6 deg toward -Y incl. 5 g load (COM margin 25.0 mm) |
| orient | OK | as modeled: support 0.0 cm2, overhang 0.4 cm2, contact 12.3 cm2, h 12 mm [next: top down 5.7; stable face 10065.6] |
| support | OK | supports off, brim off |
| strength | OK | ~0.0 MPa peak vs 18 MPa Z (across layers), safety factor ~387539.6 near [0.0, -0.0, 11.6] [rough beam estimate, solid section] — too high to mean much: declare root= on the load to check the section that carries it |
| slice | OK | 1h20m, 38.9 g (0.20mm Standard @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | WARN | cost: ~39 g, 80 min, ~EUR 0.86; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `place-card-holder.stl`
- **step**: `place-card-holder.step`
- **print**: `place-card-holder.3mf`
- **preview**: `preview.png`
