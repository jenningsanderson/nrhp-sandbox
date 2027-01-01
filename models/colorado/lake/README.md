# Lake County, Colorado — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `colorado-lake-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 10 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 7
- Index counts: `{"entries": 10, "finished": 0, "held": 3, "queued": 2, "unmatched": 5, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [70000163](70000163/README.md) | Dexter Cabin | Leadville | `fbeb133a-6d22-43db-a0d9-50a1e6edb720` | held | HELD | 2.3 |
| [70000164](70000164/README.md) | Healy House | Leadville | `c36baca0-5e9f-44ab-9e91-ec479fff01a5` | held | HELD | 3.3 |
| [80000908](80000908/README.md) | Leadville National Fish Hatchery | Leadville | `a32dd04c-10f0-4157-8c79-8050cc929b4a` | held | HELD | 3.1 |

## Census refs without a sculpt script yet

- 00000782 Derry Mining Site Camp — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 03001007 Hayden Ranch Headquarters — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100008732 Golden Burro Cafe and Lounge — status queued, held: matched strong candidate, sculpt queued (wave continues); identity/evidence check at sculpt time
- 10001088 Matchless Mine — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 66000248 Tabor Opera House — status queued, held: matched strong candidate, sculpt queued (wave continues); identity/evidence check at sculpt time
- 74000587 Interlaken Resort District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 74000588 Twin Lakes District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
