# Jefferson County, Georgia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `georgia-jefferson-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 5 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 5, "finished": 2, "held": 0, "queued": 0, "unmatched": 3, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [80001099](80001099/README.md) | Jefferson County Courthouse | Louisville | `686dc516-a73a-4900-8f23-c31f014a0721` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/3/5 = 4.00'}] |
| [84001119](84001119/README.md) | Cunningham-Coleman House | Wadley | `fd838b79-9282-4cb9-8f78-a0092b656d48` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/4/4 = 4.00'}] |

## Census refs without a sculpt script yet

- 08001320 Bartow Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 78000991 Old Market — status unmatched, held: ambiguous diamonds, coords 250m off rematch
- 93001469 Louisville Commercial Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
