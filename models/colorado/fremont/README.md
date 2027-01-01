# Fremont County, Colorado — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `colorado-fremont-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 25 · sculpt scripts: 16 · census refs without sculpt: 9
- Index counts: `{"entries": 25, "finished": 0, "held": 16, "queued": 0, "unmatched": 9, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00001648](00001648/README.md) | South Canon High School | Canon City | `cb616023-e829-4da2-886b-a0a91e00e747` | held | HELD | 3.0 |
| [01000443](01000443/README.md) | Deputy Warden's House | Canon City | `6a92377d-1660-4b8f-8ca9-721d07ec10ee` | held | HELD | 2.8 |
| [100008040](100008040/README.md) | Florence High School | Florence | `9035136f-1e5d-4b0e-8241-4a2bc8fb01c1` | held | HELD | 2.9 |
| [79000609](79000609/README.md) | McClure House | Canon City | `3f6c4b0a-c1c7-43ce-bd76-04bbe9930425` | held | HELD | 2.9 |
| [83001318](83001318/README.md) | Canon City Municipal Building | Canon City | `cb6fba43-e89b-424b-99de-1ebee6c02fad` | held | HELD | 2.2 |
| [83001319](83001319/README.md) | First Presbyterian Church | Canon City | `a95cde2c-ace6-40eb-8378-12681dd9b888` | held | HELD | 2.4 |
| [83001320](83001320/README.md) | Holy Cross Abbey | Canon City | `8422a61f-090b-4569-9ab1-2eddc1cee265` | held | HELD | 2.6 |
| [84000022](84000022/README.md) | Robison Mansion | Canon City | `874bdf3d-dabd-4cd1-99de-285b0c3e54a0` | held | HELD | 2.5 |
| [86000167](86000167/README.md) | US Post Office and Federal Building--Canon City Main | Canon City | `6c1ccad7-24b5-4fce-9d61-66c41e642154` | held | HELD | 3.1 |
| [86000174](86000174/README.md) | US Post Office--Florence Main | Florence | `6826efcc-b5e9-4d5c-b8eb-3cd043881739` | held | HELD | 2.9 |
| [86000201](86000201/README.md) | Canon City Downtown Historic District (Boundary Increase) | Canon City | `9de1acee-65bf-4bbb-af5a-09b5542c4951` | held | HELD | 2.9 |
| [94001011](94001011/README.md) | Christ Episcopal Church | Canon City | `e59c617b-f028-409a-8ebe-6b43f1098d15` | held | HELD | 2.3 |
| [96000241](96000241/README.md) | Atwater, Samuel H., House | Canon City | `6290c726-d9ad-4ea1-857f-bee517342f75` | held | HELD | 2.9 |
| [97001646](97001646/README.md) | Mount Saint Scholastica Academy, East Building | Canon City | `c4a8de22-692e-4951-864e-8db650e937b1` | held | HELD | 3.2 |
| [99000265](99000265/README.md) | Colorado Women's Prison | Canon City | `750fb361-7adc-4986-9162-1686d1d730f1` | held | HELD | 2.9 |
| [99001011](99001011/README.md) | Canon City State Armory | Canon City | `5f8d8581-403b-4e85-8c56-6ff8fc48e622` | held | HELD | 2.9 |

## Census refs without a sculpt script yet

- 02001145 Main Street Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 02001148 Rio Grande Railroad Viaduct — status unmatched, held: structure: tier S, never forced into a building footprint
- 02001410 Rouch Gulch Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 100001309 Downtown Florence Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 13000661 Greenwood Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
- 83001303 Royal Gorge Bridge and Incline Railway — status unmatched, held: structure: tier S, never forced into a building footprint
- 83003517 Canon City Downtown Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85000208 Bridge No. 10/Adelaide Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 85000210 Portland Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
