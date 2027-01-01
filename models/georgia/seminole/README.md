# Seminole County, Georgia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `georgia-seminole-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 3 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 3, "finished": 0, "held": 1, "queued": 0, "unmatched": 2, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [80001231](80001231/README.md) | Seminole County Courthouse | Donalsonville | `1b9c2b19-7706-4153-9eb8-70d62f7a6085` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.0'}] |

## Census refs without a sculpt script yet

- 02000190 Donalsonville Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 82002463 Southeastern Holiness Institute — status unmatched, held: no defensible footprint: nearest 63.6m shed, all candidates score 0, no 3-story height; possibly demolished/missing
