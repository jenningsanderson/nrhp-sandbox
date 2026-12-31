# Murray County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-murray-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 6 · sculpt scripts: 4 · census refs without sculpt: 2
- Index counts: `{"entries": 6, "finished": 1, "held": 3, "queued": 0, "unmatched": 2, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [10001180](10001180/README.md) | Travertine Nature Center | Sulphur | `632baa03-cf7f-4962-bf60-d939bac83048` | held | HELD | 3.0 |
| [84003352](84003352/README.md) | Murray County Courthouse | Sulphur | `346c55f9-6530-4fad-a4a6-1f5b1593617f` | held | HELD | 2.9 |
| [94000487](94000487/README.md) | Sulphur Armory | Sulphur | `1ad674f6-fdf3-48c2-8b55-eaa4af1f9686` | held | HELD | 3.2 |
| [94001507](94001507/README.md) | Davis Santa Fe Depot | Davis | `4d3f2471-84bc-4592-819e-6c7c2494bd30` | finished | PASS | 3.7 |

## Census refs without a sculpt script yet

- 01000662 Historic Downtown Sulphur Commercial District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 11000628 Platt National Park Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
