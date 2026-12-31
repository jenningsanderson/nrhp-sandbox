# Twin Falls County, Idaho — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `idaho-twin-falls-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 40 · sculpt scripts: 27 · packages built: 27 · package failures: 0 · census refs without sculpt: 13
- Index counts: `{"entries": 40, "finished": 8, "held": 19, "queued": 0, "unmatched": 13, "publishableRefs": 8}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [03000123](03000123/README.md) | Union School | Filer | `b79f5dc1-9f33-460a-af51-ed59c22474c1` | finished | PASS | [{'label': 'Final', 'scores': '3/3/3/3.5/4 = 3.30'}, {'label': 'Final', 'scores': '3.5/3.5/3/3.5/4 = 3.50'}] |
| [100004759](100004759/README.md) | Rogerson School | Rogerson | `4818adbc-6ae0-4b98-8ffa-9a0e74228449` | finished | PASS | [{'label': 'Final', 'scores': '3/2.5/3/3/4 = 3.10'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3/4 = 3.50'}] |
| [76000682](76000682/README.md) | Ramona Theater | Buhl | `846117e2-9d29-4a01-b2ce-ca7e9834ad8f` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [78001099](78001099/README.md) | Buhl City Hall | Buhl | `f223edad-d27e-44e5-bd8b-e2c5aeae4b24` | held | HELD | [{'label': 'Final', 'scores': '3/3.5/3/3.5/2.5 = 3.10'}, {'label': 'Final', 'scores': '3/3.5/3.5/3/2.5 = 3.10'}] |
| [78001100](78001100/README.md) | Idaho Power Substation | Twin Falls | `ba42ac85-a9ef-4dbf-beda-26a6124b9312` | finished | PASS | [{'label': 'Final', 'scores': '2.5/3/2.5/3.5/3.5 = 3.00'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.50'}] |
| [78001101](78001101/README.md) | Smith, C. Harvey, House | Twin Falls | `bcf1b57a-9ba2-4039-9ec2-75b1cc884014` | held | HELD | [{'label': 'Final', 'scores': '3/2.5/2.5/3/2.5 = 2.70'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3/2.5 = 3.20'}] |
| [79000810](79000810/README.md) | Stricker Store and Farm | Twin Falls | `bad7adf5-f065-41c9-a44f-63f3502e8af0` | held | HELD | [{'label': 'Final', 'scores': '2.5/2.5/2.5/3.5/3.5 = 2.90'}, {'label': 'Final', 'scores': '2.5/3.5/3/3.5/3.5 = 3.20'}] |
| [82000386](82000386/README.md) | McCollum, Robert, House | Twin Falls | `5ca6541c-b987-4289-bce3-46c800efbb62` | held | HELD | [{'label': 'Final', 'scores': '2.5/3/2.5/3/4 = 3.00'}, {'label': 'Final', 'scores': '2.5/3/3/3.5/4 = 3.20'}] |
| [83000290](83000290/README.md) | Schick, Henry, Barn | Buhl | `e0e044f3-302c-4021-95b8-6e49ce085456` | held | HELD | [{'label': 'Final', 'scores': '3/3/3.5/3/2.5 = 3.00'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [83000291](83000291/README.md) | Maxwell, Art and Frieda, Barn | Buhl | `bbe4302d-6700-47e9-9946-395bf594df6b` | finished | PASS | [{'label': 'Final', 'scores': '3/3/3/3.5/4 = 3.30'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/4 = 3.60'}] |
| [83000292](83000292/README.md) | Kunze, Rudolf, Barn | Buhl | `21b79d3b-e46e-4c7b-8c20-255dc1ca4c88` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3.5/2.5 = 3.00'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [83000293](83000293/README.md) | Bowlby, T. P., Barn | Buhl | `c6371020-e2de-4845-b3ab-89dcf9db8e6f` | held | HELD | [{'label': 'Final', 'scores': '3/2.5/2.5/3/4 = 3.00'}, {'label': 'Final', 'scores': '3.5/3.5/3/3/4 = 3.40'}] |
| [83000295](83000295/README.md) | Dau-Webbenhorst Barn | Buhl | `45e488f1-d8e0-4510-86d9-eaa3c00d505f` | held | HELD | [{'label': 'Final', 'scores': '3/3/3.5/3.5/2.5 = 3.10'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [84000482](84000482/README.md) | Buhl IOOF Building | Buhl | `0cfe1be4-704b-4c57-9de4-2e883880ca77` | finished | PASS | 3.5 |
| [85002158](85002158/README.md) | Hotel Buhl | Buhl | `0cfe1be4-704b-4c57-9de4-2e883880ca77` | held | HELD | [{'label': 'Final', 'scores': '3.5/3/3/3.5/3 = 3.20'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3 = 3.40'}] |
| [86002155](86002155/README.md) | Twin Falls Bank and Trust Company Building | Twin Falls | `8ff07ad5-6902-4108-8c79-2a0bfa0a2d95` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3/3.5/2.5 = 3.20'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [89000130](89000130/README.md) | US Post Office--Buhl Main | Buhl | `7bdbe93c-1175-48e9-9577-466261b6ad58` | finished | PASS | [{'label': 'Final', 'scores': '3/3/3/3/4 = 3.2'}, {'label': 'Final', 'scores': '3.5/3.5/3/3.5/4 = 3.5'}] |
| [90001218](90001218/README.md) | Lincoln School | Twin Falls | `c7ae90cb-8420-405d-9841-ceec60f982ca` | held | HELD | [{'label': 'Final', 'scores': '3.5/3/3/3/2.5 = 3.0'}] |
| [90001229](90001229/README.md) | Kimberly High School | Kimberly | `f3903e07-4093-4f55-8963-0d4d08af1807` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3/3/2.5 = 3.1'}] |
| [90001233](90001233/README.md) | Bickel School | Twin Falls | `d9c6b704-8a5c-44aa-9b5f-711a8e943501` | held | HELD | [{'label': 'Final', 'scores': '3/3/2.5/3/2.5 = 2.8'}] |
| [91000985](91000985/README.md) | Pleasant Valley School | Kimberly | `dd5e5659-8758-4ab5-bda5-fc4fcd6bd8a6` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3/3/3.5 = 3.3'}, {'label': 'Final', 'scores': '3.5/3.5/3/3.5/3.5 = 3.4'}] |
| [91000986](91000986/README.md) | Cedar Draw School | Buhl | `9709e10b-183d-4551-8da2-a5f2b3506f52` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3/3.5 = 3.4'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.5'}] |
| [93000990](93000990/README.md) | Duquesne, Achille, House | Filer | `1f216b0c-3aaf-4c1c-8945-46dd52434d8a` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3/2.5/4 = 3.3'}, {'label': 'Final', 'scores': '3.5/3.5/3/3.5/4 = 3.5'}] |
| [93000992](93000992/README.md) | Morse, Burton, House | Twin Falls | `f0f21b9e-cfb8-4cbf-970b-0791648c29a0` | held | HELD | [{'label': 'Final', 'scores': '3/3.5/3/3.5/3.5 = 3.3'}, {'label': 'Final', 'scores': '3/3.5/3/3.5/3.5 = 3.3'}] |
| [93000993](93000993/README.md) | Peck, D. H., House | Twin Falls | `014a9b0b-03f1-4ece-aa45-7bd0c1763aba` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3.5/2.5 = 3.0'}] |
| [95001059](95001059/README.md) | Twin Falls Milling and Elevator Company Warehouse | Twin Falls | `692737a6-8df3-4cf6-9e44-ba516ede6c58` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2.5 = 2.9'}] |
| [96000944](96000944/README.md) | Twin Falls Canal Company Building | Twin Falls | `6b09bc99-b936-4701-bd1a-ce1be3e90b65` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/2.5/3/2.5 = 3.0'}] |

## Census refs without a sculpt script yet

- 00000035 Twin Falls Downtown Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 01001306 Twin Falls Original Townsite Residential Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 06001075 Toana Freight Wagon Road Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 09000328 Salmon Falls Dam — status unmatched, held: structure: tier S, never forced into a building footprint
- 100007168 Brose, Robert and Augusta, Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 78001102 Twin Falls City Park Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 80001335 Alvis, James, House — status unmatched, held: no defensible footprint: nearest Texas Roadhouse 41.8m score 14.1, others >=245m commercial; likely demolished/replaced Pole Line Rd
- 86001720 Milner Dam and the Twin Falls Main Canal — status unmatched, held: structure: tier S, never forced into a building footprint
- 91000984 Hollister School — status unmatched, held: nearest candidate 433m score 0
- 91000987 Pleasant View School — status unmatched, held: nearest 34.2m score 5.8
- 92000413 Lincoln Street Electric Streetlights — status unmatched, held: object: tier S, never forced into a building footprint
- 93000991 Priebe, Walter, House — status unmatched, held: nearest 24.1m rejected wrong (54m2 too small for 1.5-story wrap-porch house); next plausible 25.7m exceeds threshold
- 96001592 Twin Falls Warehouse Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
