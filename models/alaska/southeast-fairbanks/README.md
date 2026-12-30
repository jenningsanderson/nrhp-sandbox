# Southeast Fairbanks County, Alaska — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `alaska-southeast-fairbanks-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 11 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 8
- Index counts: `{"entries": 11, "finished": 0, "held": 3, "queued": 0, "unmatched": 8, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [01000021](01000021/README.md) | Rapids Roadhouse | Delta | `b6a262bb-0e07-4da5-829d-61b0172e85ec` | held | HELD | 3.0 |
| [76000364](76000364/README.md) | Rika's Landing Roadhouse | Big Delta | `730a01e2-0320-4b63-bcdf-e397a3207ec5` | held | HELD | 3.4 |
| [80004576](80004576/README.md) | Steele Creek Roadhouse | Eagle | `b24931dc-498c-4836-906d-875cd91bb0d6` | held | HELD | 3.2 |

## Census refs without a sculpt script yet

- 01001053 Chicken Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 04001569 Slana Roadhouse — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 06000435 F.E. Company Dredge No. 4 — status unmatched, held: structure: tier S, never forced into a building footprint
- 13000543 Alaska--Canada Military Highway (Segment) — status unmatched, held: structure: tier S, never forced into a building footprint
- 70000919 Fort Egbert — status unmatched, held: site: tier S, never forced into a building footprint
- 75002161 Kink, The — status unmatched, held: site: tier S, never forced into a building footprint
- 79003756 Sullivan Roadhouse — status unmatched, held: site: tier S, never forced into a building footprint
- 91000252 Big Delta Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
