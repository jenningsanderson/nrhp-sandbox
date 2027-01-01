# Garfield County, Colorado — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `colorado-garfield-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 20 · sculpt scripts: 13 · packages built: 13 · package failures: 0 · census refs without sculpt: 7
- Index counts: `{"entries": 20, "finished": 0, "held": 13, "queued": 0, "unmatched": 7, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [03001360](03001360/README.md) | Canyon (Canon) Creek School, District No. 32 | Glenwood Springs | `b0464d29-5268-46d0-b8d8-7fd167b1e60d` | held | HELD | 2.8 |
| [10000536](10000536/README.md) | Wasson--McKay Place | Parachute | `af2863a4-3a3e-4ad7-9647-aacbb55e84ce` | held | HELD | 2.9 |
| [13000871](13000871/README.md) | Nunns, John Herbert, House | Silt | `b39eefb4-253a-4bbc-bbec-0e61b7aa0dfa` | held | HELD | 2.6 |
| [16000074](16000074/README.md) | Western Hotel | Glenwood Springs | `4296a366-7625-4f6d-a66b-ef118277cd3c` | held | HELD | 2.7 |
| [83001295](83001295/README.md) | Battlement Mesa Schoolhouse | Battlement Mesa | `1ca26e98-cd0d-4e7c-a666-72e9a0fefcb1` | held | HELD | 3.0 |
| [86000186](86000186/README.md) | US Post Office--Rifle Main | Rifle | `6463da10-57e9-479c-abfc-414ff36ed9e3` | held | HELD | 3.0 |
| [86001350](86001350/README.md) | Starr Manor | Glenwood Springs | `1f1b4487-b5f1-4026-8abb-41fdd5a6de6d` | held | HELD | 3.2 |
| [86002807](86002807/README.md) | Taylor, Edward T., House | Glenwood Springs | `6972ead8-38de-4ca1-bb45-cfc9afc3a6a1` | held | HELD | 2.9 |
| [97000593](97000593/README.md) | Sumers Lodge | Glenwood Springs | `0d19206c-d069-4917-b77b-a4cf68016636` | held | HELD | 2.6 |
| [98000292](98000292/README.md) | Earnest Ranch | Glenwood Springs | `b495c4fa-6974-4d6c-8c4c-0970bbff828e` | held | HELD | 2.4 |
| [98001244](98001244/README.md) | Glenwood Springs Hydroelectric Plant | Glenwood Springs | `fd6f1d02-ef5c-4713-8dec-f7ed47af4fbc` | held | HELD | 3.0 |
| [99000824](99000824/README.md) | Citizens National Bank Building | Glenwood Springs | `25c36608-0c14-4e32-8455-24d07af2871d` | held | HELD | 3.0 |
| [99001145](99001145/README.md) | Missouri Heights School | Carbondale | `9db6c77b-1e9b-4cfa-b19d-bf58e8adb087` | held | HELD | 3.3 |

## Census refs without a sculpt script yet

- 13000524 Holland--Thompson Property — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 77000376 Hotel Colorado — status unmatched, held: no candidate footprint within 300m of NRHP point
- 80000900 Havemeyer-Willcox Canal Pumphouse and Forebay — status unmatched, held: site: tier S, never forced into a building footprint
- 85000211 Satank Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 85000212 South Canon Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 85000213 Rifle Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 96001331 Cardiff Coke Ovens — status unmatched, held: structure: tier S, never forced into a building footprint
