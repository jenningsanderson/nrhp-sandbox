# Carteret County, North-Carolina — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-carolina-carteret-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census refs: 16 · index entries: 16 · sculpt scripts: 6 · canonical packaged scripts/models: 6 · packages built: 6 · package failures: 0 · census refs without sculpt: 10
- Index counts: `{"entries": 16, "finished": 2, "held": 4, "queued": 0, "unmatched": 10, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [04000828](04000828/README.md) | Morehead City Municipal Building | Morehead City | `19e7065a-491f-4600-ba40-b0f08e131d79` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3/4/2 = 3.2'}] |
| [100006852](100006852/README.md) | Earle W. Webb, Jr. Memorial Civic Center and Library | Morehead City | `ce98b5bb-3fa9-4457-939c-53936521ea8b` | finished | PASS | 4.2 |
| [70000445](70000445/README.md) | Fort Macon | Atlantic Beach | `64c4a622-55c8-4e1e-a062-327a436b9764` | held | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3/3.5/4.5 = 3.6'}] |
| [73001302](73001302/README.md) | Gibbs House | Beaufort | `957d1f68-ae91-4632-8cb3-8d9782224425` | finished | PASS | 3.7 |
| [73001303](73001303/README.md) | Henry, Jacob, House | Beaufort | `827230e2-3725-4bd1-bee4-64d9e2ab1b4d` | held | HELD | 3.2 |
| [84000528](84000528/README.md) | Carteret County Home | Beaufort | `b86acde9-1379-4421-830d-d1a079787ca1` | held | HELD | 2.8 |

## Census refs without a sculpt script yet

- 00000692 Cape Lookout Village Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 03000266 Morehead City Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 05000381 Salter--Battle Hunting and Fishing Lodge — status unmatched, held: Lodge demolished 2021 by Park Service (safety hazard/disrepair, cabin-culture/NPS-derived account); nearest footprint 40.2m score 0 is not the lodge (likely outbuilding/remnant). No defensible footprint.
- 15000421 HMT BEDFORDSHIRE (shipwreck and remains) — status unmatched, held: site: tier S, never forced into a building footprint
- 15000804 U-352 (submarine) shipwreck and remains — status unmatched, held: site: tier S, never forced into a building footprint
- 72000097 Cape Lookout Light Station — status unmatched, held: structure: tier S, never forced into a building footprint
- 74001331 Beaufort Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 74001332 Old Burying Ground — status unmatched, held: site: tier S, never forced into a building footprint
- 78000267 Portsmouth Village — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 88003436 Cape Lookout Coast Guard Station — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
