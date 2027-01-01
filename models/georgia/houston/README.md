# Houston County, Georgia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `georgia-houston-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 4, "finished": 0, "held": 2, "queued": 0, "unmatched": 2, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [04000241](04000241/README.md) | New Perry Hotel | Perry | `bc9941ca-29e2-4e26-831a-008ebe0e0ea8` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.8'}] |
| [07001336](07001336/README.md) | Warner Robins Depot | Warner Robins | `a2f32a01-aef3-4c33-930f-4d54d882a898` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/2/4 = 3.2'}] |

## Census refs without a sculpt script yet

- 79000731 Davis-Felton Plantation — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 91000681 Log Dogtrot House — status unmatched, held: zero candidates
