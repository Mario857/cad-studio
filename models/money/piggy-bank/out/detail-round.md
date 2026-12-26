# piggy-bank / round — PASS (1 warn)

ready to print: yes (audit v6)

| check | status | result |
|---|---|---|
| mesh | OK | 222.01 cm3, bbox 155.4x158x99.6 mm, 2 body, 191894 tris |
| keep | OK | pig: 1 working solid(s) complete, 2 opening(s) clear |
| holes | OK | no unplanned openings (2 holes through, as expected) |
| probe | SKIP | no probes in META or detail.py: only the keep line protects the function |
| walls | OK | thinnest ~2.40 mm (p2), median 3.9 mm |
| support | WARN | supports ON (tree), brim off for 3.8 cm2, from the bed only — redesign (chamfers <=45 deg, teardrops) to avoid |
| slice | OK | 4h40m, 115.5 g (0.20mm Standard @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle); plain version 3h42m, 98.9 g |
| use | OK | tips at 61.5 deg toward -Y incl. 600 g load (COM margin 43.6 mm) |
| note | OK | pig: hollow 499 cm3 before the working parts |

## Files

- **print**: `piggy-bank-round.3mf`
- **picture**: `detail.png`
