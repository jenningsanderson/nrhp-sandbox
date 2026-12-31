# Los Alamos County, New-Mexico — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `new-mexico-los_alamos-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 6 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 5
- Index counts: `{"entries": 6, "finished": 0, "held": 1, "queued": 0, "unmatched": 5, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [15000493](15000493/README.md) | United States Post Office-Los Alamos, New Mexico | Los Alamos | `5d4ebeb6-9b1d-4733-8c89-5b02ee9a58cc` | held | HELD | [{'label': 'Final', 'scores': '3.0/3.0/2.5/3.5/3.5 = 3.1'}, {'label': 'Re-Judge', 'scores': '3.5/3.0/3.0/3.5/3.5 = 3.3'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/3.5/3.5 = 3.4'}] |

## Census refs without a sculpt script yet

- 03001141 Bayo Road — status unmatched, held: structure: tier S, never forced into a building footprint
- 03001409 Grant Road — status unmatched, held: structure: tier S, never forced into a building footprint
- 04001478 Lujan Road — status unmatched, held: structure: tier S, never forced into a building footprint
- 66000893 Los Alamos Scientific Laboratory — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 87001452 Bandelier CCC Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
