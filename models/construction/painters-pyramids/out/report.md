# painters-pyramids — PASS (2 warn)

ready to print: no — probe (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 3.55 cm3, bbox 40x40x32 mm, 1 body, 3804 tris |
| status | OK | draft |
| walls | OK | thinnest ~1.29 mm (p2), median 1.4 mm |
| spec | OK | no UNVERIFIED dims, assumptions+risks stated |
| probe | WARN | has screw/pin holes but no META probes: nothing proves they are open; add one `hole` (insert: `blind`, keyhole: `slot`) probe per screw |
| use | OK | tips at 31.7 deg toward -Y incl. 3000 g load (COM margin 19.6 mm) |
| orient | OK | fixed rot (0, 0, 0): support 0.1 cm2, overhang 0.5 cm2, contact 7.1 cm2, h 32 mm |
| support | OK | supports off, brim off |
| strength | OK | ~4.2 MPa peak vs 22 MPa Z (across layers), safety factor ~5.3 near [-0.0, 0.0, 31.4] [rough beam estimate, solid section] |
| slice | OK | 1h04m, 26.3 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | WARN | cost: ~26 g, 64 min, ~EUR 0.58; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `painters-pyramids.stl`
- **step**: `painters-pyramids.step`
- **print**: `painters-pyramids.3mf`
- **preview**: `preview.png`
