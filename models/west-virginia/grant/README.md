# Grant County, West-Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-grant-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 7 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 5
- Index counts: `{"entries": 7, "finished": 2, "held": 0, "queued": 0, "unmatched": 5, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [75001885](75001885/README.md) | Snyder, Noah, Farm | Lahmansville | `6abf9926-af06-4703-a752-de4010107312` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.0/3.5/3.5/3.5 = 3.40'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.50'}] |
| [79003306](79003306/README.md) | Grant County Courthouse | Petersburg | `7e28c595-c726-4e6b-804a-32083911763d` | finished | PASS | [{'label': 'Final', 'scores': '3.0/3.0/2.5/3.5/3.5 = 3.10'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.50'}] |

## Census refs without a sculpt script yet

- 05001008 Gormania Presbyterian Church — status unmatched, held: no defensible footprint: nearest candidate 429.5m score 0.0
- 70000653 Fairfax Stone Site — status unmatched, held: site: tier S, never forced into a building footprint
- 75001886 Manor, The — status unmatched, held: no defensible footprint: nearest candidate 14.6m score 25.4
- 86000776 Hermitage Motor Inn — status unmatched, held: top footprint is Grant County Courthouse (duplicate point claim); likely Hermitage footprint 5611b1c4-714c-44d4-bd32-3c8eabdd119d named, merged; needs reassignment
- 93000490 Rohrbaugh Cabin — status unmatched, held: no defensible footprint: nearest candidate 341.0m score 0.0
