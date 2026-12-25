# pot-feet — PASS (1 warn)

ready to print: no — spec (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 15.89 cm3, bbox 39x24x22 mm, 1 body, 704 tris |
| status | OK | draft |
| walls | OK | thinnest ~15.61 mm (p2), median 24.0 mm |
| spec | WARN | 7 dim(s) tagged MEASURED but described as chosen/typical (e.g. 'lift (ledge height above ground)      16.0  MEASURED (design'): retag DESIGN if nothing mates with it, else UNVERIFIED |
| probe | SKIP | no META probes declared |
| use | OK | tips at 36.0 deg toward -Y incl. 10194 g load (COM margin 11.6 mm) |
| orient | OK | as modeled: support 0.0 cm2, overhang 0.0 cm2, contact 8.8 cm2, h 22 mm [next: -Y down 3.1; +Y down 3.1] |
| support | OK | supports off, brim off |
| strength | OK | ~0.1 MPa peak vs 18 MPa Z (across layers), safety factor ~135.1 near [1.2, 0.0, 15.7] [rough beam estimate, solid section] — too high to mean much: declare root= on the load to check the section that carries it |
| slice | OK | 47m, 29.2 g (0.20mm Standard @BBL H2C + Bambu ASA @BBL H2C) |
| cost | OK | cost: ~29 g, 47 min, ~EUR 0.82; first print risk: MEDIUM |

## Files

- **stl**: `pot-feet.stl`
- **step**: `pot-feet.step`
- **print**: `pot-feet.3mf`
- **preview**: `preview.png`
