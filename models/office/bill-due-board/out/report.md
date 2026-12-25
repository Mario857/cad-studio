# bill-due-board — PASS (2 warn)

ready to print: no — spec (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 287.62 cm3, bbox 268x16x237.5 mm, 11 body, 93620 tris |
| status | OK | draft |
| walls | OK | thinnest ~0.93 mm (p2), median 5.0 mm |
| spec | WARN | 2 UNVERIFIED dim(s): print a fit gauge/coupon first, ask user to confirm |
| fit | OK | 11 parts print separately, all > 0.2 mm apart |
| probe | OK | 12 passed: left opening for the head, left screw seat, left slide path, left head room, left lip behind the head, left lip behind the head, ... |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (-90, 0, 0): support 0.0 cm2, overhang 1.4 cm2, contact 564.7 cm2, h 16 mm |
| support | OK | supports off, brim on |
| strength | SKIP | see `Loads:` in the docstring |
| slice | OK | 4h08m, 138.8 g (0.20mm Standard @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | WARN | cost: ~139 g, 248 min, ~EUR 3.05; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `bill-due-board.stl`
- **step**: `bill-due-board.step`
- **print**: `bill-due-board.3mf`
- **preview**: `preview.png`
