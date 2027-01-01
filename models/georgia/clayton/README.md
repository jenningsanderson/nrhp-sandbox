# Clayton County, Georgia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `georgia-clayton-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 4, "finished": 0, "held": 2, "queued": 0, "unmatched": 2, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [72000382](72000382/README.md) | Stately Oaks | Jonesboro | `5458e6d0-e793-4146-9aff-9bf5a161468d` | held | HELD | [{'label': 'Final', 'scores': '3.5/2.5/3.5/3/2.5 = 3.0'}] |
| [79000712](79000712/README.md) | Rex Mill | Rex | `20a7b2d2-c67b-40da-b644-08c7b3f122b4` | held | HELD | [{'label': 'Final', 'scores': '3/2.5/3/2.5/2.5 = 2.7'}] |

## Census refs without a sculpt script yet

- 72000381 Jonesboro Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 84000972 Crawford-Dorsey House and Cemetery — status unmatched, held: demolished burned 1984
