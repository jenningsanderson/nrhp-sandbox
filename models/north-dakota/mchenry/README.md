# McHenry County, North-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-dakota-mchenry-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 9 · sculpt scripts: 4 · packages built: 4 · package failures: 0 · census refs without sculpt: 5
- Index counts: `{"entries": 9, "finished": 1, "held": 3, "queued": 0, "unmatched": 5, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [80002917](80002917/README.md) | McHenry County Courthouse | Towner | `43f0f613-f1d3-4b84-825a-15624a155813` | held | HELD | 3.0 |
| [82001343](82001343/README.md) | Hotel Berry | Velva | `0f2e79ec-bf8f-4ce7-b108-90ad40aad16b` | held | HELD | 3.2 |
| [94001216](94001216/README.md) | Norway Lutheran Church and Cemetery | Denbigh | `712f7488-833f-47cd-876a-848be6aaea7d` | finished | PASS | 3.5 |
| [96001066](96001066/README.md) | Sevareid, Alfred and Clara, House | Velva | `8f9b9ac3-6369-4c98-af06-eaf0d414f594` | held | HELD | 3.1 |

## Census refs without a sculpt script yet

- 11000140 Lower Souris National Wildlife Refuge Airplane Hangar — status unmatched, held: unmatched tier B: nearest footprint 28.1m (>25m) 60.4m2 size-mismatched vs 768sqft T-plan hangar; no defensible footprint
- 77001509 Granville State Bank — status unmatched, held: unmatched tier B: no footprint within 87m; nomination 26x51ft bank not in Overture 2026-12-16.0 (demolished or missing)
- 87001789 Liberty Baptist Church — status unmatched, held: unmatched tier B: no Overture building within 600m of NRHP point; church footprint absent (demolished/moved or missing)
- 97000180 Westgaard Bridge — status unmatched, held: structure: tier S, never forced into a building footprint (Westgaard Bridge)
- 97000181 Elliott Bridge — status unmatched, held: structure: tier S, never forced into a building footprint (Elliott Bridge)
