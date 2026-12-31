# Kiowa County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-kiowa-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 6 · sculpt scripts: 4 · packages built: 4 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 6, "finished": 1, "held": 3, "queued": 0, "unmatched": 2, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [78002240](78002240/README.md) | Hobart City Hall | Hobart | `eeec8b3d-1815-4a67-aba9-58e3018bd724` | held | HELD | 3.4 |
| [80003267](80003267/README.md) | Hobart Public Library | Hobart | `eeec8b3d-1815-4a67-aba9-58e3018bd724` | held | HELD | — |
| [84003094](84003094/README.md) | Kiowa County Courthouse | Hobart | `d4a710b5-5ab7-445a-bdf8-10a6919d5fd8` | held | HELD | 3.0 |
| [95001418](95001418/README.md) | Hobart Rock Island Depot | Hobart | `71c160dd-b390-40f8-948f-5315f063dd0f` | finished | PASS | 3.6 |

## Census refs without a sculpt script yet

- 05000130 Downtown Hobart Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 11000338 Joyce House — status unmatched, held: no defensible footprint: nearest candidate 266.9m score 0.0
