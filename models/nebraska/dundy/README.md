# Dundy County, Nebraska — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `nebraska-dundy-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 2 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 2, "finished": 0, "held": 1, "queued": 0, "unmatched": 1, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100006190](100006190/README.md) | Zorn Theatre | Benkelman | `7f0cc1bc-059b-46a6-8201-7c47bd68587a` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/4 = 3.2'}] |

## Census refs without a sculpt script yet

- 89002237 Dundy County Courthouse — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
