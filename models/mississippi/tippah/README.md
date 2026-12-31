# Tippah County, Mississippi — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `mississippi-tippah-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 3 · sculpt scripts: 1 · census refs without sculpt: 2
- Index counts: `{"entries": 3, "finished": 1, "held": 0, "queued": 0, "unmatched": 2, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00001056](00001056/README.md) | US Post Office, Old--Ripley | Ripley | `a2aacbc6-77b3-4d56-ad7b-e539464449ac` | finished | PASS | 3.8 |

## Census refs without a sculpt script yet

- 05000281 Ripley Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 79003383 Blue Mountain College Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
