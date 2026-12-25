# receipt-wall-clip — PASS (3 warn)

ready to print: no — spec (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 131.86 cm3, bbox 60x114.6x100 mm, 3 body, 5214 tris |
| status | OK | draft |
| walls | OK | thinnest ~0.76 mm (p2), median 5.0 mm |
| spec | WARN | 2 UNVERIFIED dim(s): print a fit gauge/coupon first, ask user to confirm |
| fit | OK | 3 parts print separately, all > 0.2 mm apart |
| probe | OK | 18 passed: TO PAY: head entry, TO PAY: shank at the top of the slot, TO PAY: head seat, TO PAY: plate behind the head, TO PAY: plate behind the head, TO PAY: top edge closed, ... |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 90, 0): support 0.9 cm2, overhang 1.9 cm2, contact 22.4 cm2, h 60 mm |
| support | WARN | supports off, brim on; 0.9 cm2 needs support but supports=off |
| strength | SKIP | see `Loads:` in the docstring |
| slice | OK | 3h46m, 119.1 g (0.20mm Standard @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | WARN | cost: ~119 g, 226 min, ~EUR 2.62; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `receipt-wall-clip.stl`
- **step**: `receipt-wall-clip.step`
- **print**: `receipt-wall-clip.3mf`
- **preview**: `preview.png`
