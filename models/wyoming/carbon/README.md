# Carbon County, Wyoming — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `wyoming-carbon-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 41 · sculpt scripts: 19 · packages built: 19 · package failures: 0 · census refs without sculpt: 22
- Index counts: `{"entries": 41, "finished": 7, "held": 12, "queued": 0, "unmatched": 22, "publishableRefs": 7}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [01000300](01000300/README.md) | Willis House | Encampment | `c54787a7-ecc3-4ed1-b4ea-fe4833f07091` | finished | PASS | 3.5 |
| [08000289](08000289/README.md) | The Fossil Cabin | Medicine Bow | `f6405fcc-e7d6-475a-a2aa-6765ded49210` | held | HELD | 3.4 |
| [100009172](100009172/README.md) | Lora Webb Nichols House | Encampment | `7f144510-74cc-4238-bcc7-48becfe41a02` | held | HELD | 3.2 |
| [74002024](74002024/README.md) | Hotel Wolf | Saratoga | `75097e7c-d2d4-4176-983f-7d04e2342492` | held | HELD | 3.2 |
| [78002818](78002818/README.md) | Virginian Hotel | Medicine Bow | `85cfe185-d616-4280-b07b-a21b24015db4` | finished | PASS | 3.5 |
| [78002824](78002824/README.md) | Saratoga Masonic Hall | Saratoga | `1844b3eb-31f8-463c-ae2a-a06a188ebb57` | held | HELD | 2.9 |
| [82001830](82001830/README.md) | Jim Baker Cabin | Savery | `03608c41-d8b6-48aa-9a9d-7c480506adf6` | held | HELD | 3.2 |
| [82001831](82001831/README.md) | Ferris Mansion | Rawlins | `819787a8-e285-487b-85c8-16550742ddc1` | held | HELD | 3.4 |
| [82001832](82001832/README.md) | Medicine Bow Union Pacific Depot | Medicine Bow | `468348a5-10a5-451c-b376-054da1aebf7d` | finished | PASS | 3.6 |
| [83004277](83004277/README.md) | Hanna Community Hall | Hanna | `a27a0de3-4c2e-4040-854b-e385417de48a` | finished | PASS | 3.6 |
| [84003635](84003635/README.md) | Divide Sheep Camp | Baggs | `ddd770cf-5a37-48ac-8761-03862ff1168b` | held | HELD | 3.3 |
| [84003644](84003644/README.md) | First State Bank of Baggs | — | `b2adc0fb-b33d-4d1e-9e06-cd6e8239e5c9` | held | HELD | 3.0 |
| [84003649](84003649/README.md) | France Memorial United Presbyterian Church | — | `6402f2ce-f434-402d-8542-fc980115f81a` | held | HELD | 3.3 |
| [84003656](84003656/README.md) | Hugus Hardware | — | `ba7eb589-9044-45e8-adf4-51bff044e203` | held | HELD | 2.8 |
| [86001101](86001101/README.md) | Jack Creek Guard Station | — | `e91cef51-a989-4482-b13f-95a94f0123fa` | finished | PASS | 3.5 |
| [86001393](86001393/README.md) | Stockgrowers Bank | Dixon | `4c78f92b-aedd-4235-b1f8-144f136bc41f` | finished | PASS | 3.5 |
| [86002329](86002329/README.md) | Stone Wall Ranch | Savery | `43097d45-0021-4812-ba71-68d25df0913a` | held | HELD | 3.3 |
| [86003233](86003233/README.md) | Elk Mountain Hotel | Elk Mountain | `d2bf5752-4bb9-4e7e-a335-b639fa87ad06` | held | HELD | 3.0 |
| [93000883](93000883/README.md) | Union Pacific Railroad Depot | Rawlins | `d06e5a39-dd56-40cf-a6fe-037f888e90fc` | finished | PASS | 3.7 |

## Census refs without a sculpt script yet

- 10000930 JO Ranch Rural Historic Landscape — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 10001048 Carbon Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
- 11000748 Headquarters Park Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 12000054 Site 32 SL-O Intermediate Field Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 66000753 Sun, Tom, Ranch — status unmatched, held: held-unmatched: Tom Sun Ranch NHL, only 3 unnamed ML candidates 428-491m NE inside 4160-acre polygon, none assignable to ranch house/outbuildings (largest E-W axis conflicts nomination N-S house, no Mapillary, post-1996 visitors-centre conversion); verified footprint/site plan owed
- 69000185 Fort Steele — status unmatched, held: site: tier S, never forced into a building footprint
- 70000668 Fort Halleck — status unmatched, held: site: tier S, never forced into a building footprint
- 70000669 Bridger's Pass — status unmatched, held: site: tier S, never forced into a building footprint
- 71000885 Platte River Crossing — status unmatched, held: site: tier S, never forced into a building footprint
- 73001927 Grand Encampment Mining Region: Boston Wyoming Smelter Site — status unmatched, held: site: tier S, never forced into a building footprint
- 73001928 Grand Encampment Mining Region: Ferris-Haggarty Mine Site — status unmatched, held: site: tier S, never forced into a building footprint
- 78002823 Ryan Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 83003360 Wyoming State Penitentiary District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 83004268 Arlington — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85000416 DFU Elk Mountain Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 85000417 DML-Butler Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 85000418 DMJ Pick Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 85001119 Downtown Rawlins Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 87000918 Parco Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 94000276 Brush Creek Work Center — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 99001141 Rawlins Residential Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 99001221 Downtown Rawlins Historic District (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
