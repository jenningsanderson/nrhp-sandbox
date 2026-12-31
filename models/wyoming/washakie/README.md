# Washakie County, Wyoming — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `wyoming-washakie-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 7 · sculpt scripts: 5 · packages built: 5 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 7, "finished": 1, "held": 4, "queued": 0, "unmatched": 2, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100007002](100007002/README.md) | West Side School | Worland | `6c5f14ac-7371-45c2-b535-80d2d9010a62` | held | HELD | 3.1 |
| [16000265](16000265/README.md) | Parks, Emerson, House | Ten Sleep | `0a021bbf-5e26-4cde-9f42-7df62024ceb0` | held | HELD | 3.0 |
| [86000310](86000310/README.md) | Worland House | Worland | `4ea03f9c-8ad9-402b-bbbd-40fd2ccc98d4` | held | HELD | [{'label': 'Judge table', 'scores': '2.5 / 2.5 / 2.5 / 2.5 / 2.0 / 2.40 (footprint/massing/roof/facade/identity/mean)'}] |
| [86002321](86002321/README.md) | Ainsworth House | Big Trails | `86176a84-dd3c-41cc-8c6e-64c6b07b2a4b` | held | HELD | 3.2 |
| [86002324](86002324/README.md) | Ten Sleep Mercantile | Ten Sleep | `8304e790-9da4-4f27-a09e-10f1d8df09ed` | finished | PASS | [{'label': 'Judge table', 'scores': '3.5 / 3.0 / 2.5 / 3.5 / 4.5 / 3.40 (footprint/massing/roof/facade/identity/mean)'}] |

## Census refs without a sculpt script yet

- 16000781 Saban, James T., Lookout — status unmatched, held: structure: tier S, never forced into a building footprint
- 92000123 Worland Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
