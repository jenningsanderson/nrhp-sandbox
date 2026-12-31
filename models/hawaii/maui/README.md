# Maui County, Hawaii — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `hawaii-maui-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 41 · sculpt scripts: 21 · packages built: 21 · package failures: 0 · census refs without sculpt: 20
- Index counts: `{"entries": 41, "finished": 3, "held": 18, "queued": 0, "unmatched": 20, "publishableRefs": 3}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00000663](00000663/README.md) | Puunene School | Puunene | `e4667c22-7cda-4348-baad-8450f99f79e9` | finished | PASS | [{'label': 'Final', 'scores': '2.5/3.0/3.0/3.0/4.0 = 3.10'}, {'label': 'Initial', 'scores': 'massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3.'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/4.0 = 3.60'}] |
| [00000665](00000665/README.md) | Keanae School | Keanae | `25f51132-018f-4ba5-82aa-1c150d7d2d9e` | held | HELD | [{'label': 'Final', 'scores': '3.0/2.5/3.0/3.5/3.5 = 3.10'}, {'label': 'Initial', 'scores': 'massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3.'}, {'label': 'Re-Judge', 'scores': '3.5/3.0/3.0/3.5/3.5 = 3.30'}] |
| [00000666](00000666/README.md) | Wailuku School | Wailuku | `efc669ae-5392-4d92-b28f-a46b46da8175` | held | HELD | [{'label': 'Final', 'scores': '2.5/2.5/3.0/2.5/2.5 = 2.60'}, {'label': 'Initial', 'scores': 'massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3.'}, {'label': 'Re-Judge', 'scores': '3.0/3.0/3.0/2.5/2.5 = 2.80'}] |
| [01000616](01000616/README.md) | Gomes, Frank and Theresa, House | Makawao | `acc71d9f-4540-48ff-a7e9-5697606fd5e8` | held | HELD | [{'label': 'Final', 'scores': '2.5/3.0/3.0/3.0/2.5 = 2.80'}, {'label': 'Initial', 'scores': 'massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3.'}, {'label': 'Re-Judge', 'scores': '3.0/3.0/3.0/3.0/2.5 = 2.90'}] |
| [100010125](100010125/README.md) | The Bookkeeper's House, Pioneer Mill-Lahaina Ice Co. | Lahaina | `33a749bd-cf2d-4522-a5fd-40c54d65238f` | held | HELD | [{'label': 'Final', 'scores': '2.5/2.0/2.0/2.0/3.5 = 2.40'}, {'label': 'Initial', 'scores': 'massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3.'}, {'label': 'Re-Judge', 'scores': '2.5/2.0/2.0/2.0/3.5 = 2.40'}] |
| [13000458](13000458/README.md) | Kaluakini, William K., House | Lahaina | `6115f630-0b05-4058-a818-3316a79a79e8` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.0/3.5/2.5/3.5 = 3.20'}, {'label': 'Initial', 'scores': 'massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3.'}, {'label': 'Re-Judge', 'scores': '3.5/3.0/3.5/2.5/3.5 = 3.20'}] |
| [13000795](13000795/README.md) | Ma'alaea General Store | Wailuku | `ad11e5e7-92f6-4123-9a8b-98946de68835` | held | HELD | [{'label': 'Final', 'scores': '3.0/2.5/3.0/3.0/3.5 = 3.00'}, {'label': 'Re-Judge', 'scores': '3.5/3.0/3.5/3.5/3.5 = 3.40'}] |
| [16000274](16000274/README.md) | Kahului Railroad Administration Building | Kahului | `6c3565b2-a545-4b7c-ba79-df3bc04b04dc` | held | HELD | [{'label': 'Final', 'scores': '3.0/2.5/3.0/3.5/3.0 = 3.00'}, {'label': 'Re-Judge', 'scores': '3.0/3.5/3.5/3.5/3.0 = 3.30'}] |
| [73000678](73000678/README.md) | Old Bailey House | Wailuku | `fb43d455-c225-40ea-8ccb-f4409c0ff24b` | held | HELD | [{'label': 'Final', 'scores': '2.5/2.0/2.5/3.0/2.5 = 2.50'}, {'label': 'Re-Judge', 'scores': '3.0/3.5/3.5/3.0/2.5 = 3.10'}] |
| [75000622](75000622/README.md) | Kaahumanu Church | Wailuku | `2e75356b-bd9c-4311-9103-b671a618e26b` | held | HELD | [{'label': 'Final', 'scores': '3.0/2.5/3.0/3.0/2.5 = 2.80'}, {'label': 'Re-Judge', 'scores': '3.0/3.5/3.5/3.0/3.0 = 3.20'}] |
| [76000662](76000662/README.md) | Hale Pa'i | Lahainaluna | `78caa0a7-09a3-4742-b607-d5a935ff724e` | held | HELD | [{'label': 'Final', 'scores': '3.5/2.5/2.5/3.5/2.5 = 2.90'}, {'label': 'Re-Judge', 'scores': '3.5/3.0/3.5/3.5/2.5 = 3.20'}] |
| [78001028](78001028/README.md) | Maui Jinsha Mission | Wailuku | `99c87352-50aa-4de8-b9c6-0e36e52569c1` | held | HELD | [{'label': 'Final', 'scores': '2.5/3.0/2.5/2.5/3.0 = 2.70'}, {'label': 'Re-Judge', 'scores': '3.0/3.0/3.0/3.5/3.0 = 3.10'}] |
| [82000171](82000171/README.md) | Chee Kung Tong Society Building | Wailuku | `5133b5bc-1425-4bac-9150-a9505a6acf06` | held | HELD | [{'label': 'Final', 'scores': '3.0/3.0/3.0/2.5/3.5 = 3.00'}, {'label': 'Re-Judge', 'scores': '3.0/3.0/3.0/3.5/3.5 = 3.30'}] |
| [82000172](82000172/README.md) | Ket Hing Society Building | Keokea | `f3cc24f6-4c40-4d12-89d6-3a74306cd5da` | held | HELD | [{'label': 'Final', 'scores': '3.0/3.0/2.5/2.5/3.0 = 2.80'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.0/3.5/3.0 = 3.30'}] |
| [82000173](82000173/README.md) | Wo Hing Society Building | Lahaina | `b641f94c-d78a-4b34-8ea0-c70b945405b8` | held | HELD | [{'label': 'Final', 'scores': '2.5/3.0/3.0/3.0/2.0 = 2.70'}, {'label': 'Re-Judge', 'scores': '3.0/3.0/3.0/3.5/2.0 = 2.90'}] |
| [84002640](84002640/README.md) | Hardy House | Makawao | `d094e916-b818-4c9a-a503-e4fdce3c1a03` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.0/3.0/3.0/3.5 = 3.20'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.50'}] |
| [85003227](85003227/README.md) | Makawao Union Church | Paia | `b6dbb482-0030-4118-8e38-b4685ed961e0` | held | HELD | [{'label': 'Final', 'scores': '3.0/2.5/3.0/2.0/2.0 = 2.50'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/2.0 = 3.20'}] |
| [88002533](88002533/README.md) | Wananalua Congregational Church | Hana | `db9f97cf-6a01-4032-a96f-34d8dd6b39c9` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.50'}, {'label': 'Re-Judge', 'scores': '4.0/3.5/3.5/3.5/3.5 = 3.60'}] |
| [91001086](91001086/README.md) | Hana District Police Station and Courthouse | Hana | `6f638555-327e-4c13-8060-e99fdb592458` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.0/3.0/3.0/2.5 = 3.00'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.0/3.5/2.5 = 3.20'}] |
| [94000384](94000384/README.md) | Waihee Church | Waihee | `8b8967e1-3508-406d-aa79-29425f22ee33` | held | HELD | [{'label': 'Final', 'scores': '4.0/4.0/3.5/3.5/2.5 = 3.50'}, {'label': 'Re-Judge', 'scores': '4.0/4.0/3.5/4.0/2.5 = 3.60'}] |
| [94001622](94001622/README.md) | Iao Theater | Wailuku | `680e7f3e-edb7-4fe6-a13c-a66c681a4845` | held | HELD | [{'label': 'Final', 'scores': '3.0/3.0/3.5/3.0/1.5 = 2.80'}, {'label': 'Re-Judge', 'scores': '3.5/3.0/3.5/3.5/1.5 = 3.00'}] |

## Census refs without a sculpt script yet

- 00000662 Kaupo School — status unmatched, held: no defensible footprint: nearest candidate 273m from NRHP point
- 00000664 Paia School — status unmatched, held: no candidate footprint within 300m of NRHP point
- 00000667 Baldwin, Henry Perrine, High School — status unmatched, held: no defensible footprint: nearest candidate 294m from NRHP point (campus not in Overture near point)
- 00001284 Bank of Hawaii--Haiku Branch — status unmatched, held: no candidate footprint within 300m of NRHP point
- 01000615 Hana Belt Road — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 08001065 Ka'ahumanu Avenue--Naniloa Drive Overpass — status unmatched, held: structure: tier S, never forced into a building footprint
- 11000437 Baldwin, Fred C., Memorial Home — status unmatched, held: no defensible footprint: nearest candidate 167m, next 93m unverified; not forced
- 66000300 Piilanihale Heiau — status unmatched, held: structure: tier S, never forced into a building footprint
- 66000301 Loaloa Heiau — status unmatched, held: site: tier S, never forced into a building footprint
- 66000302 Lahaina Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 66000304 Hokukano-Ualapue Complex — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 79000762 Meyer, R. W., Sugar Mill — status unmatched, held: structure: tier S, never forced into a building footprint
- 82001724 U.S. Coast Guard Molokai Light — status unmatched, held: structure: tier S, never forced into a building footprint
- 83000255 Holy Ghost Catholic Church — status unmatched, held: no defensible footprint: only candidate 161m from NRHP point
- 85002972 Halekii-Pihana Heiau — status unmatched, held: site: tier S, never forced into a building footprint
- 86000189 Haiku Mill — status unmatched, held: site: tier S, never forced into a building footprint
- 86001624 Wailuku Civic Center Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 96001503 Kalepolepo Fishpond — status unmatched, held: site: tier S, never forced into a building footprint
- 97000408 King Kamehameha III's Royal Residential Complex — status unmatched, held: site: tier S, never forced into a building footprint
- 98001287 Wai'ale Drive Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
