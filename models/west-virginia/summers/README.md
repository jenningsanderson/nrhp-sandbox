# Summers County, West-Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-summers-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 9 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 8
- Index counts: `{"entries": 9, "finished": 1, "held": 0, "queued": 0, "unmatched": 8, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [81000608](81000608/README.md) | Summers County Courthouse | Hinton | `00a17756-0fb2-4143-9127-79c103aed838` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.0/3.0/3.5/3.5 = 3.30'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.50'}] |

## Census refs without a sculpt script yet

- 01000775 Cooper's Mill — status unmatched, held: no defensible footprint: nearest candidate 113.6m score 0.0
- 05000661 Hinton Historic District (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100006824 Hilltop Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
- 76001946 Graham, Col. James, House — status unmatched, held: no defensible footprint: nearest candidate 9.1m score 30.9
- 80004042 Jordan's Chapel — status unmatched, held: no defensible footprint: nearest candidate 299.0m score 0.0
- 84003670 Hinton Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85000404 Pence Springs Hotel Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 88002956 Gwinn, Samuel, Plantation — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
