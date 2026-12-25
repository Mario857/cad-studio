# cat-hole-trowel — PASS (1 warn)

ready to print: yes, but it is a big first print: offer a test piece (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 38.11 cm3, bbox 160x52x21.3 mm, 1 body, 1170 tris |
| status | OK | draft |
| walls | OK | thinnest ~0.77 mm (p2), median 3.46 mm |
| spec | OK | no UNVERIFIED dims, assumptions+risks stated |
| probe | OK | 5 passed: spine rib, deep rib at the neck, wide neck, rib fades out, hang hole |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (90, 0, 0): support 0.0 cm2, overhang 0.2 cm2, contact 25.1 cm2, h 52 mm |
| support | OK | supports off, brim on |
| strength | OK | ~11.0 MPa peak vs 38 MPa XY (along layers), safety factor ~3.5 near [58.8, -5.4, -2.8] [beam at declared root, solid section] |
| slice | OK | 1h17m, 33.6 g (0.20mm Standard @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | WARN | cost: ~34 g, 77 min, ~EUR 0.74; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `cat-hole-trowel.stl`
- **step**: `cat-hole-trowel.step`
- **print**: `cat-hole-trowel.3mf`
- **preview**: `preview.png`
