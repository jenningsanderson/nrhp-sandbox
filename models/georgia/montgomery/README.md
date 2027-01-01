# Montgomery County, Georgia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `georgia-montgomery-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 2 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 2, "finished": 0, "held": 1, "queued": 0, "unmatched": 1, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [80001122](80001122/README.md) | Montgomery County Courthouse | Mounty Vernon | `9e0f7505-3920-4dea-b9a2-f0d2dec91750` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/4 = 3.40'}] |

## Census refs without a sculpt script yet

- 12000382 McArthur, Willie T., Farm — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
