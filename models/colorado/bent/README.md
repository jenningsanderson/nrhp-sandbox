# Bent County, Colorado — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `colorado-bent-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 8 · sculpt scripts: 3 · census refs without sculpt: 5
- Index counts: `{"entries": 8, "finished": 1, "held": 2, "queued": 0, "unmatched": 5, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [07001392](07001392/README.md) | Las Animas Post Office | Las Animas | `7a6b55a1-b363-4180-a2f2-a083415a529a` | finished | PASS | 3.7 |
| [10000505](10000505/README.md) | Bent County High School | Las Animas | `0a9c838e-52aa-4122-b917-6fc6bd115ad1` | held | HELD | 2.9 |
| [76000546](76000546/README.md) | Bent County Courthouse and Jail | Las Animas | `61bcc11b-b930-4231-9028-05d9091dc86b` | held | HELD | 3.0 |

## Census refs without a sculpt script yet

- 04000388 Fort Lyon — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100000472 Fort Lyon National Cemetery — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100005980 Boggsville (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85000189 Prowers Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 86002841 Boggsville — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
