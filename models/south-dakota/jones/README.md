# Jones County, South-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `south-dakota-jones-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 5 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 5, "finished": 2, "held": 1, "queued": 0, "unmatched": 2, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [14001178](14001178/README.md) | Murdo State Bank | Murdo | `ad5472f9-f979-4b30-bf33-e3e1152c52f9` | held | HELD | [{'label': 'Judge table', 'scores': '3.5 / 3.5 / 3.5 / 3.5 / 2.5 / 3.30 (footprint/massing/roof/facade/identity/mean)'}] |
| [88000022](88000022/README.md) | Immanuel Lutheran Church | Murdo | `4f59ad15-5cc2-4761-8018-8d8f78b4656c` | finished | PASS | 3.7 |
| [95001471](95001471/README.md) | Freier Round Barn | Draper | `9d707288-47e0-4252-a4c1-8fd8c2a2954b` | finished | PASS | 3.6 |

## Census refs without a sculpt script yet

- 12000486 Weigandt Barn — status unmatched, held: top candidate score 0.0 at 258 m below match bar (score>=34 or <=25 m with road/name convergence); no defensible footprint
- 93001295 Capa Bridge — status unmatched, held: structure: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
