# band-clamp-corners — PASS (3 warn)

ready to print: no — spec, strength (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 23.28 cm3, bbox 35x35x36 mm, 1 body, 2046 tris |
| status | OK | draft |
| walls | OK | thinnest ~1.90 mm (p2), median 16.64 mm |
| spec | WARN | 5 dim(s) tagged MEASURED but described as chosen/typical (e.g. 'channel width 27, depth 3.0    MEASURED (free design choice,'): retag DESIGN if nothing mates with it, else UNVERIFIED |
| probe | SKIP | no META probes declared |
| use | OK | tips at 36.3 deg toward +X (COM margin 12.9 mm) |
| orient | OK | fixed rot (0, 0, 0): support 0.0 cm2, overhang 0.2 cm2, contact 8.2 cm2, h 36 mm |
| support | OK | supports off, brim off |
| strength | WARN | ~29.0 MPa peak vs 45 MPa XY (along layers), safety factor ~1.6 near [9.3, 9.3, 8.7] [rough beam estimate, solid section] — a guess at where it breaks: declare root= on the load, or justify by hand calculation |
| slice | OK | 1h05m, 42.0 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | WARN | cost: ~42 g, 65 min, ~EUR 0.92; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `band-clamp-corners.stl`
- **step**: `band-clamp-corners.step`
- **print**: `band-clamp-corners.3mf`
- **preview**: `preview.png`
