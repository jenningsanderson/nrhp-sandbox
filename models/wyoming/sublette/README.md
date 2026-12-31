# Sublette County, Wyoming — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `wyoming-sublette-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 20 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 18
- Index counts: `{"entries": 20, "finished": 0, "held": 2, "queued": 0, "unmatched": 18, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [01001525](01001525/README.md) | Church of St. Hubert the Hunter and Library | Bondurant | `d4d8f76a-949d-4d9a-8973-9f1179464572` | held | HELD | 3.0 |
| [100012057](100012057/README.md) | Emerson School | Boulder | `6b798ae0-33a7-4d81-9598-db3561beeaa9` | held | HELD | 2.8 |

## Census refs without a sculpt script yet

- 09000454 Sommers Ranch Headquarters Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100000525 Lander Road-New Fork River Crossing — status unmatched, held: site: tier S, never forced into a building footprint
- 100000925 Cora Townsite — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100009516 Big Sandy Lodge — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 12001224 Green River Drift Trail Traditional Cultural Property — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 16000648 Craig Cabin — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 66000763 Upper Green River Rendezvous Site — status unmatched, held: site: tier S, never forced into a building footprint
- 70000676 Father DeSmet's Prairie Mass Site — status unmatched, held: site: tier S, never forced into a building footprint
- 70000677 Fort Bonneville — status unmatched, held: site: tier S, never forced into a building footprint
- 83003364 Redick Lodge — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85000437 DDZ Bridge over New Fork River — status unmatched, held: structure: tier S, never forced into a building footprint
- 85000438 ENP Bridge over Green River — status unmatched, held: structure: tier S, never forced into a building footprint
- 85000870 Steele Homestead — status unmatched, held: held-unmatched: 14 contributing buildings, no site plan, multiple plausible house footprints
- 87000773 New Fork — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 87000778 Circle Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 88000552 Jensen Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 90001387 Daniel School — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 93000230 Log Cabin Motel — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
