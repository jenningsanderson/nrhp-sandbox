# Johnson County, Wyoming — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `wyoming-johnson-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 22 · sculpt scripts: 9 · packages built: 9 · package failures: 0 · census refs without sculpt: 13
- Index counts: `{"entries": 22, "finished": 1, "held": 8, "queued": 0, "unmatched": 13, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [11000772](11000772/README.md) | Blue Gables Motel | Buffalo | `fdd31aac-a665-4cc7-94e1-be93589a470f` | held | HELD | 2.8 |
| [76001949](76001949/README.md) | Carnegie Public Library | Buffalo | `fe49043b-fb1c-41fe-be8f-d8d249bd6f84` | held | HELD | 3.1 |
| [76001951](76001951/README.md) | Johnson County Courthouse | Buffalo | `f8b7c2d7-1f32-462f-81d2-9e270fe4ecbc` | held | HELD | 3.4 |
| [76001952](76001952/README.md) | Methodist Episcopal Church | Buffalo | `b1047798-37fa-4112-8f5f-454eb9e17d87` | held | HELD | 3.1 |
| [76001953](76001953/README.md) | St. Luke's Episcopal Church | Buffalo | `42092edf-7a07-4a4d-bacc-ad27717554f8` | held | HELD | 3.1 |
| [85000248](85000248/README.md) | Union Congregational Church and Parsonage | Buffalo | `6e19d307-33a5-449c-becd-ae57ac72cb72` | held | HELD | 3.1 |
| [87000785](87000785/README.md) | US Post Office--Buffalo Main | Buffalo | `84e0789b-d734-439b-9604-577f58e96b7f` | held | HELD | 3.4 |
| [93001185](93001185/README.md) | Holland House | Buffalo | `6293d94c-8b65-4b9e-8c8a-0696320684be` | held | HELD | 2.9 |
| [98001377](98001377/README.md) | Sussex Post Office and Store | Kaycee | `1807a2e6-11b3-42d9-9025-eee4b114dfe9` | finished | PASS | 3.5 |

## Census refs without a sculpt script yet

- 13001064 Beaver Creek Ranch Headquarters — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 16000053 Spear-O-Wigwam Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 66000756 Fort Phil Kearny and Associated Sites — status unmatched, held: site: tier S, never forced into a building footprint
- 70000672 Fort Reno — status unmatched, held: site: tier S, never forced into a building footprint
- 76001950 Fort McKinney — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 77001382 Cantonment Reno — status unmatched, held: site: tier S, never forced into a building footprint
- 79002609 Dull Knife Battlefield — status unmatched, held: site: tier S, never forced into a building footprint
- 84000392 HF Bar Ranch Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 84003676 Main Street Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85000425 EDL Peloux Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 85000426 AJX Bridge over South Fork and Powder River — status unmatched, held: structure: tier S, never forced into a building footprint
- 85000427 EDZ Irigary Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 93000198 TA Ranch Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
