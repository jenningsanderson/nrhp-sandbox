# Berrien County, Georgia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `georgia-berrien-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 4, "finished": 2, "held": 1, "queued": 0, "unmatched": 1, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [02000758](02000758/README.md) | Alapaha Colored School | Alapaha | `381a9422-8cb7-4712-ac33-9e2a4e5d5245` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/4/3.5 = 3.6'}] |
| [82002384](82002384/README.md) | Berrien County Jail | Nashville | `e58a1b25-35be-4348-b0e5-ab04ebce9fbe` | finished | PASS | [{'label': 'Final', 'scores': '3/3.5/3.5/3.5/4 = 3.5'}] |
| [94001636](94001636/README.md) | Harrison, William G., House | Nashville | `82fe8e70-0aad-47e5-a86c-29dffec6f9ee` | held | HELD | [{'label': 'Final', 'scores': '3.5/3/3.5/3.5/3.5 = 3.4'}] |

## Census refs without a sculpt script yet

- 77000409 Berrien County Courthouse — status unmatched, held: footprint absent/fragment, coords 276m east rematch Town Square
