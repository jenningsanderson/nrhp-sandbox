# Clay County, Kansas — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `kansas-clay-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 4, "finished": 1, "held": 1, "queued": 0, "unmatched": 2, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [73000746](73000746/README.md) | Clay County Courthouse | Clay Center | `5ba17c50-01c9-419b-a5c0-0e2f590137a0` | finished | PASS | [{'label': 'Final', 'scores': '3.5/4/3.5/4/3.5 = 3.7'}] |
| [87000933](87000933/README.md) | Clay Center Carnegie Library | Clay Center | `a89dcc90-bb5f-4fcf-ac10-26416a25004c` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3/3.5/3.5 = 3.4'}] |

## Census refs without a sculpt script yet

- 01001108 Auld Stone Barn — status unmatched, held: zero candidates rural barn
- 100005716 Clay Center Downtown Historic District (Additional Documentation) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
