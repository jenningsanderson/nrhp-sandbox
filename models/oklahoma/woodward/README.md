# Woodward County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-woodward-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 5 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 5, "finished": 0, "held": 3, "queued": 0, "unmatched": 2, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [07000915](07000915/README.md) | Woodward Federal Courthouse and Post Office | Woodward | `eb4b4c37-af46-4e52-8f27-e49e3c713273` | held | HELD | [{'label': 'Final', 'scores': '3/3.5/3/3/4 = 3.30'}] |
| [08001153](08001153/README.md) | Woodward Theater, The | Woodward | `4e14fa32-daad-48ce-95b3-1e5d992ce04b` | held | HELD | [{'label': 'Final', 'scores': '2.5/2.5/3/3/1 = 2.40'}] |
| [83004225](83004225/README.md) | Stein, L. L., House | Woodward | `4ccb2ce9-f1d9-4aac-a9e7-f9ed89da3470` | held | HELD | [{'label': 'Final', 'scores': '3/2.5/3/4/3 = 3.10'}] |

## Census refs without a sculpt script yet

- 71000675 Fort Supply Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 88001359 Woodward Crystal Beach Park — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
