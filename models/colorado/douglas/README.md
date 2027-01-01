# Douglas County, Colorado — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `colorado-douglas-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 24 · sculpt scripts: 13 · census refs without sculpt: 11
- Index counts: `{"entries": 24, "finished": 0, "held": 13, "queued": 0, "unmatched": 11, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [16000836](16000836/README.md) | Dyer, Samuel, House | Castle Rock | `b461771e-5599-479e-8b18-b78f82c4ee68` | held | HELD | 2.9 |
| [74000575](74000575/README.md) | Castle Rock Depot | Castle Rock | `e4bfd966-55b0-4d08-b22b-9ecfc8e9251a` | held | HELD | 3.3 |
| [74000576](74000576/README.md) | Glen Grove School | Palmer Lake | `15dc3f2a-dbd2-491f-a788-6f0a0354bd01` | held | HELD | 3.3 |
| [74000578](74000578/README.md) | Kinner, John, House | Sedalia | `686d5889-5da4-4f5f-869d-4102a1d58d63` | held | HELD | 2.7 |
| [78000856](78000856/README.md) | Spring Valley School | Larkspur | `0154c2e8-cf38-405a-87a6-d192d8504431` | held | HELD | 2.9 |
| [78000857](78000857/README.md) | Indian Park School | Sedalia | `a3b6b265-8564-41dc-a078-6f33a4a84e17` | held | HELD | 3.1 |
| [84000827](84000827/README.md) | Castle Rock Elementry School | Castle Rock | `c0787a1b-3671-454a-8a64-2e2a0df9b15c` | held | HELD | 2.5 |
| [89000332](89000332/README.md) | Ruth Memorial Methodist Episcopal Church | Parker | `6d0723bd-31d4-4d89-b321-33d4a97b160e` | held | HELD | 3.1 |
| [90001502](90001502/README.md) | Pike's Peak Grange No. 163 | Franktown | `136a6e52-3922-429f-8b6c-115674be1efd` | held | HELD | 2.9 |
| [92001847](92001847/README.md) | Hammar, Benjamin, House | Castle Rock | `3914bffd-c076-48c0-babd-066c31bb464c` | held | HELD | 3.1 |
| [95000440](95000440/README.md) | First National Bank of Douglas County | Castle Rock | `1407af63-f26f-45a7-af9c-73745c1b7457` | held | HELD | 2.3 |
| [95001117](95001117/README.md) | Louviers Village Club | Louviers | `6a37dadc-e019-48ef-8c03-d1e13dcdd793` | held | HELD | 2.6 |
| [97000594](97000594/README.md) | Keystone Hotel | Castle Rock | `d74688e4-c1a5-4ee5-aefb-a7c1ee5932be` | held | HELD | 2.9 |

## Census refs without a sculpt script yet

- 02001147 Cherry Creek Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 03000237 Santa Fe Railway Water Tank — status unmatched, held: structure: tier S, never forced into a building footprint
- 03000518 Devils Head Lookout — status unmatched, held: site: tier S, never forced into a building footprint
- 73000471 Church of St. Philip-in-the-Field and Bear Canon Cemetery — status unmatched, held: no defensible footprint: nearest candidate 234.9m score 0
- 74000577 Quick, Ben, Ranch and Fort — status unmatched, held: site: tier S, never forced into a building footprint
- 75000517 Bear Canon Agricultural District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 91001418 Sinclaire, Reginald, House — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 94001228 Cherokee Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 95000795 Daniels Park — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 98000247 American Federation of Human Rights Headquarters — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 99000710 Louviers Village — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
