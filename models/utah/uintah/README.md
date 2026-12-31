# Uintah County, Utah — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `utah-uintah-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 17 · sculpt scripts: 10 · packages built: 10 · package failures: 0 · census refs without sculpt: 7
- Index counts: `{"entries": 17, "finished": 0, "held": 10, "queued": 0, "unmatched": 7, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [01000317](01000317/README.md) | Smith, Francis 'Frank' and Eunice, House | Vernal | `ed0af209-69ab-4643-b012-f1cb4a44b78f` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/4/3 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/2/2/4/3 = 2.80'}] |
| [04001422](04001422/README.md) | Martin, Manfred and Ethel, House | Vernal | `88c5d696-2c2f-4551-9938-ef71685e8781` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/2/2 = 2.40'}, {'label': 'Re-Judge', 'scores': '3/3/2/2/2 = 2.40'}] |
| [04001423](04001423/README.md) | Washington School--Vernal LDS Relief Society Hall | Vernal | `cf9c3d86-699d-4906-ae61-3bf6af33a47b` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/3/2 = 2.60'}, {'label': 'Re-Judge', 'scores': '3/2/2/3/2 = 2.40'}] |
| [06000231](06000231/README.md) | Siddoway, William and Emily, House | Vernal | `3cf0c22a-7e9b-43e5-ae93-baa9b23e4913` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/3/4 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/2/3/3/4 = 3.00'}] |
| [08001155](08001155/README.md) | Bank of Vernal | Vernal | `178ac209-712f-4919-9a4c-00062d9f33aa` | held | HELD | [{'label': 'Final', 'scores': '2/2/2/3/3 = 2.40'}, {'label': 'Re-Judge', 'scores': '2/2/2/3/3 = 2.40'}] |
| [100010522](100010522/README.md) | Wong Sing Warehouse | Fort Duchesne | `680d9bad-ced0-499c-a010-1310392f0b36` | held | HELD | [{'label': 'Final', 'scores': '2/2/1/2/4 = 2.20'}, {'label': 'Re-Judge', 'scores': '2/2/1/2/4 = 2.20'}] |
| [82004166](82004166/README.md) | Curry, Lewis, House | Vernal | `bc951fee-3ab6-448e-8f64-2bfdd942727a` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/4/2 = 2.60'}, {'label': 'Re-Judge', 'scores': '3/3/2/4/2 = 2.80'}] |
| [85000049](85000049/README.md) | St. Paul's Episcopal Church and Lodge | Vernal | `e8c6ef31-f00c-44e0-8eb4-83888db3e941` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/3/4 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/4 = 3.20'}] |
| [86003401](86003401/README.md) | Quarry Visitor Center | Dinosaur National Monument | `1aa9caac-40f8-4418-8a13-712f82e0f2e8` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/2/4 = 2.60'}, {'label': 'Re-Judge', 'scores': '3/2/2/3/4 = 2.80'}] |
| [99000401](99000401/README.md) | Fenn--Bullock House | Vernal | `a58979a9-94be-4ca4-8d19-c6dc40f4ca8d` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/4/4 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/2/3/4/4 = 3.20'}] |

## Census refs without a sculpt script yet

- 00000354 Carter Road — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100009526 Dine-A-Ville Dinosaur — status unmatched, held: object: tier S, never forced into a building footprint
- 75001828 McConkie Ranch Petroglyphs — status unmatched, held: site: tier S, never forced into a building footprint
- 85000286 Vernal Tithing Office — status unmatched, held: Point-in footprint de0e5e3b is 833 m2 merged temple-grounds complex, far larger than one-story stone temple-form tithing office; no separate small footprint identifiable (278 m2 N-S and 143 m2 candidates north ambiguous/other buildings). No defensible footprint.
- 86003394 Morris, Josie Bassett, Ranch Complex — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 86003400 Douglass, Earl, Workshop--Laboratory — status unmatched, held: Only candidate within 25 m is Quarry Exhibit Hall (1aa9caac), the Quarry Visitor Center footprint (duplicate GERS, sculpted under 86003401); square stone flat-roof workshop has no Overture footprint (next candidate 98.7 m).
- 97001465 Gibson--Sowards House — status unmatched, held: Nearest footprint 38.2 m south (156 m2) and another house-size 105 m2 at 50.4 m north; no candidate <=25 m and no address/size convergence to choose between them.
