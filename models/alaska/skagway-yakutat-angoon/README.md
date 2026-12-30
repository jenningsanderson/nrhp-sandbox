# Skagway-Yakutat-Angoon County, Alaska — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `alaska-skagway-yakutat-angoon-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 24 · sculpt scripts: 5 · packages built: 5 · package failures: 0 · census refs without sculpt: 19
- Index counts: `{"entries": 24, "finished": 0, "held": 5, "queued": 0, "unmatched": 19, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [80000750](80000750/README.md) | St. John the Baptist Chapel | Naknek | `86a31602-598e-49d3-b43c-6c6873861b73` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.5/4.0/2.0 = 3.30'}, {'label': 'Final', 'scores': '4.0/4.0/3.5/4.0/2.0 = 3.50'}] |
| [80004589](80004589/README.md) | St. John the Baptist Church | Angoon | `39bcc23c-8d6f-41d8-ad0c-856b2d908078` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.0/3.5/4.0/2.5 = 3.30'}, {'label': 'Final', 'scores': '3.5/3.5/4.0/4.0/2.5 = 3.50'}] |
| [95001299](95001299/README.md) | Windfall Harbor Shelter Cabin | Angoon | `8da50cc2-9992-4f99-ac2e-9b5f840b2ab9` | held | HELD | [{'label': 'Final', 'scores': '2.0/2.0/2.0/3.0/2.0 = 2.20'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/2.0 = 3.20'}] |
| [95001301](95001301/README.md) | Lake Guerin West Shelter Cabin | Angoon | `b4a53f62-8081-45f4-9399-7dba183714ee` | held | HELD | [{'label': 'Final', 'scores': '1.5/2.0/1.5/3.0/2.0 = 2.00'}, {'label': 'Final', 'scores': '3.0/3.5/3.0/3.5/2.0 = 3.00'}] |
| [95001304](95001304/README.md) | Thayer Lake North Shelter Cabin | Angoon | `fa3372b3-a82a-451f-b0fb-5a3da98ed500` | held | HELD | [{'label': 'Final', 'scores': '2.0/2.0/2.0/3.0/2.5 = 2.30'}, {'label': 'Final', 'scores': '3.0/3.0/3.0/3.5/2.5 = 3.00'}] |

## Census refs without a sculpt script yet

- 66000943 Skagway Historic District and White Pass — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 72001593 New Russia Site — status unmatched, held: site: tier S, never forced into a building footprint
- 75002120 Chilkoot Trail — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 75002160 Cape Spencer Lighthouse — status unmatched, held: structure: tier S, buildings first, never forced into a footprint this run; named Cape Spencer Light footprint 306m2 at 9m recorded in topCandidates for later structure pass
- 76002189 Klondike Goldrush National Historical Park — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 95001291 Hasselborg Cabin — status unmatched, held: no Overture candidates within search radius at remote site; documented building footprint absent, tier C
- 95001292 Big Shaheen Cabin — status unmatched, held: no Overture candidates within search radius at remote site; documented building footprint absent, tier C
- 95001294 Distin Lake Shelter Cabin — status unmatched, held: no Overture candidates within search radius at remote site; documented building footprint absent, tier C
- 95001295 Beaver Lake Dam — status unmatched, held: structure: tier S, buildings first, never forced into a footprint this run
- 95001296 Alexander Lake Shelter Cabin — status unmatched, held: no Overture candidates within search radius at remote site; documented building footprint absent, tier C
- 95001297 Mole Harbor Shelter Cabin — status unmatched, held: no Overture candidates within search radius at remote site; documented building footprint absent, tier C
- 95001298 Thayer Lake South Shelter Cabin — status unmatched, held: no Overture candidates within search radius at remote site; documented building footprint absent, tier C
- 95001300 Hasselborg Lake South Shelter Cabin — status unmatched, held: no Overture candidates within search radius at remote site; documented building footprint absent, tier C
- 95001302 Mitchell Bay Shelter Cabin — status unmatched, held: no Overture candidates within search radius at remote site; documented building footprint absent, tier C
- 95001303 Davidson Lake Shelter Cabin — status unmatched, held: no Overture candidates within search radius at remote site; documented building footprint absent, tier C
- 95001306 Lake Guerin East Shelter Cabin — status unmatched, held: no Overture candidates within search radius at remote site; documented building footprint absent, tier C
- 95001307 Hasselborg Lake North Shelter Cabin — status unmatched, held: no Overture candidates within search radius at remote site; documented building footprint absent, tier C
- 95001308 Hasselborg Lake East Shelter Cabin — status unmatched, held: no Overture candidates within search radius at remote site; documented building footprint absent, tier C
- 95001309 Thayer Lake East Shelter Cabin — status unmatched, held: site: tier S, never forced into a building footprint
