# Idaho County, Idaho — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `idaho-idaho-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 41 · sculpt scripts: 14 · packages built: 14 · package failures: 0 · census refs without sculpt: 27
- Index counts: `{"entries": 41, "finished": 4, "held": 10, "queued": 0, "unmatched": 27, "publishableRefs": 4}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00000792](00000792/README.md) | Gold Point Mill | Elk City | `9de383c1-804a-4be6-9957-5d9af4ed3181` | held | HELD | [{'label': 'Final', 'scores': '3/3/2.5/3/2.5 = 2.8'}] |
| [01000979](01000979/README.md) | Riggins Motel | Riggins | `3e487e4b-bdd0-40ec-97a8-e4e83f4bb685` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3/3.5/4 = 3.5'}] |
| [03001366](03001366/README.md) | Baker, James V. and Sophia, House | Cottonwood | `7f48ad97-2256-46be-a847-333b4bf692b9` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/2.5/2.5 = 2.8'}] |
| [05000337](05000337/README.md) | Foskett, Dr. Wilson, Home and Drugstore | White Bird | `ae942eaf-50b5-4952-9b4c-ff6193489849` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3/3/3.5 = 3.3'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.5'}] |
| [100002295](100002295/README.md) | Gardiner Peak Lookout | Darby (MT) | `bdf68ad5-4382-427a-b186-873abbd9943e` | finished | PASS | [{'label': 'Final', 'scores': '3.5/2.5/3.5/3.5/4 = 3.4'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/4 = 3.6'}] |
| [100002296](100002296/README.md) | Salmon Mountain Lookout | Darby (MT) | `565417a7-b90e-4be0-a310-924db6e2f5be` | held | HELD | [{'label': 'Final', 'scores': '3.5/2.5/3/3/2.5 = 2.9'}] |
| [100010901](100010901/README.md) | Riggins High School | Riggins | `64c0d89a-82e8-4d00-810a-b5fb27835f73` | held | HELD | [{'label': 'Final', 'scores': '3/2/3/4/2 = 2.80'}] |
| [72000441](72000441/README.md) | Burgdorf | Warrens | `a6679bf2-0a43-40fd-8045-2c4e4066f1ee` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/4/3 = 3.40'}, {'label': 'Final', 'scores': '4/3/3/4/3 = 3.40'}] |
| [76000674](76000674/README.md) | First Presbyterian Church | Kamiah | `10a85593-e2c3-4db1-8020-123b5e1559d0` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/4/2 = 3.20'}] |
| [78001067](78001067/README.md) | State Bank of Kooskia | Kooskia | `7542e04a-1ea4-4fbe-9e57-abe675a3c443` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [79000790](79000790/README.md) | St. Gertrude's Convent and Chapel | Cottonwood | `7e7bc40f-64b3-40d1-989c-061e944f8e89` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [82002512](82002512/README.md) | Aitken Barn | Riggins | `b62b45cb-828a-4600-955b-98d8edcf10db` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/3/2 = 3.00'}] |
| [92000307](92000307/README.md) | Foster, Blacky, House | Shoup | `cc9ef13d-2736-4d94-91b8-a989dbb9c33c` | held | HELD | [{'label': 'Final', 'scores': '3/2/3/3/2 = 2.60'}] |
| [99001412](99001412/README.md) | Blue Fox Theatre | Grangeville | `b574a334-1206-4c79-8bd9-814ec9a1c234` | finished | PASS | 3.6 |

## Census refs without a sculpt script yet

- 01000536 Elk City Wagon Road-Vicory Gulch--Smith Grade Segment — status unmatched, held: site: tier S, never forced into a building footprint
- 03001388 Chamberlain Ranger Station Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 07000037 Campbell's Ferry — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 07000544 Elfers, Jurden Henry, Barn and Field — status unmatched, held: nearest 148m, 479.8m2 vs documented 38x48ft barn
- 100001053 Yawwinma Traditional Cultural Property — status unmatched, held: site: tier S, never forced into a building footprint
- 100002786 Butts Point Creek Fire Lookout — status unmatched, held: no candidate footprints
- 10001200 Tolo Lake — status unmatched, held: site: tier S, never forced into a building footprint
- 13000902 Deep Creek Ranger Station — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 16000806 Big Cedar School — status unmatched, held: no defensible footprint: nearest candidate 37.3m score 2.7
- 74000332 White Bird Battlefield — status unmatched, held: site: tier S, never forced into a building footprint
- 74000740 White Bird Grade — status unmatched, held: structure: tier S, never forced into a building footprint
- 76000675 McBeth, Sue, Cabin — status unmatched, held: no defensible footprint: nearest candidate 441.6m score 0.0
- 78001063 Moore, Jim, Place — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 87001561 Meinert Ranch Cabin — status unmatched, held: no defensible footprint: nearest candidate 422.3m score 0.0
- 87002152 Bemis, Polly, House — status unmatched, held: no defensible footprint: nearest candidate 234.5m score 0.0
- 90000891 Celadon Slope Garden — status unmatched, held: site: tier S, never forced into a building footprint
- 90000892 Chi-Sandra Garden — status unmatched, held: site: tier S, never forced into a building footprint
- 90000893 Ah Toy Garden — status unmatched, held: site: tier S, never forced into a building footprint
- 90000894 Old China Trail — status unmatched, held: site: tier S, never forced into a building footprint
- 90000931 Fenn Ranger Station — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 90000932 Moose Creek Administrative Site — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 94000268 Carey Dome Fire Lookout — status unmatched, held: no candidate footprint within 300m of NRHP point
- 94000270 Chinese Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
- 94000271 Warren Guard Station, Building 1206 — status unmatched, held: no defensible footprint: nearest candidate 493.7m score 0.0
- 94001017 Cold Meadows Guard Station — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 94001018 Chinese Mining Camp Archeological Site — status unmatched, held: site: tier S, never forced into a building footprint
- 94001019 Arctic Point Fire Lookout — status unmatched, held: structure: tier S, never forced into a building footprint
