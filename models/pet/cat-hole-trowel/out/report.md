# cat-hole-trowel — PASS (1 warn)

ready to print: yes, but it is a big first print: offer a test piece (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 20.63 cm3, bbox 160x52x14.7 mm, 1 body, 1314 tris |
| status | OK | draft |
| walls | OK | thinnest ~0.77 mm (p2), median 2.42 mm |
| spec | OK | no UNVERIFIED dims, assumptions+risks stated |
| probe | OK | 3 passed: spine rib, rib fades out, hang hole |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (90, 0, 0): support 0.0 cm2, overhang 6.8 cm2, contact 20.0 cm2, h 52 mm |
| support | OK | supports off, brim on |
| strength | OK | ~12.2 MPa peak vs 38 MPa XY (along layers), safety factor ~3.1 near [126.0, -5.0, 0.6] [beam at declared root, solid section] |
| slice | OK | 1h10m, 21.0 g (0.20mm Standard @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | WARN | cost: ~21 g, 70 min, ~EUR 0.46; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `cat-hole-trowel.stl`
- **step**: `cat-hole-trowel.step`
- **print**: `cat-hole-trowel.3mf`
- **preview**: `preview.png`
