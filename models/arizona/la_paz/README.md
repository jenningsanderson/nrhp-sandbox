# La Paz County, Arizona — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `arizona-la_paz-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 5 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 5, "finished": 2, "held": 1, "queued": 0, "unmatched": 2, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [71000122](71000122/README.md) | Old Presbyterian Church | Parker | `5bb37038-e717-46a5-a300-e296001c61c7` | finished | PASS | 3.6 |
| [75000369](75000369/README.md) | Parker Jail | Parker | `452c4fdd-f0ff-4c4d-aa0c-58a8d88b758b` | finished | PASS | 3.6 |
| [75000370](75000370/README.md) | Harquahala Peak Observatory | Wenden | `762440a9-5db1-4b02-a3d0-7d807e5a9ac2` | held | PASS | [{'label': 'Final', 'scores': '4/3/4/3/4 = 3.60'}] |

## Census refs without a sculpt script yet

- 11000054 Hi Jolly Monument — status unmatched, held: object: tier S, never forced into a building footprint
- 12001010 Classroom Building, Poston Elementary School, Unit 1 — status unmatched, held: nomination not digitized; nearest 39.2m two similar bars, no defensible identity
