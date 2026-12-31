# Boyd County, Nebraska — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `nebraska-boyd-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 3 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 3, "finished": 0, "held": 1, "queued": 0, "unmatched": 2, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [91001751](91001751/README.md) | SS Peter & Paul Catholic School | Butte | `8462c010-47ff-4451-8aa7-ff26ba675fab` | held | HELD | [{'label': 'Final', 'scores': '4/3/4/4/2 = 3.4'}] |

## Census refs without a sculpt script yet

- 90000984 White Horse Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 92000769 Ponca Creek Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
