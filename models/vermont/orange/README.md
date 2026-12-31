# Orange County, Vermont — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `vermont-orange-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 60 · sculpt scripts: 20 · packages built: 20 · package failures: 0 · census refs without sculpt: 40
- Index counts: `{"entries": 60, "finished": 5, "held": 15, "queued": 0, "unmatched": 40, "publishableRefs": 5}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [01000215](01000215/README.md) | South Tunbridge Methodist Episcopal Church | Tunbridge | `198fa3d6-bff0-4d97-8350-e152300dfee3` | finished | PASS | 3.6 |
| [02000662](02000662/README.md) | West Fairlee Center Church | West Fairlee | `a0862393-9e4b-40f5-980f-3bc52e2ac5e2` | finished | PASS | 3.5 |
| [03000738](03000738/README.md) | Brock Hill Schoolhouse | Newbury | `954d4bc8-8f6b-485b-bccf-b1d645f4317e` | held | HELD | 3.2 |
| [100010811](100010811/README.md) | Braintree Hill Meetinghouse and Cemetery | Braintree | `b488284f-2b18-42c1-9ebe-882f8e056fb4` | held | HELD | 3.0 |
| [14000044](14000044/README.md) | Fairlee Town Hall | Fairlee | `9091e401-4d73-49c7-b461-558e22078e66` | held | HELD | 3.4 |
| [66000795](66000795/README.md) | Morrill, Justin Smith, Homestead | Strafford | `13e35269-d4d6-47df-8fb8-5262a2a2608a` | held | HELD | 3.3 |
| [73000196](73000196/README.md) | Chandler Music Hall and Bethany Parish House | Randolph | `0ee053c5-3aaa-4c54-aa63-3d8fb78c8a1e` | held | HELD | 3.2 |
| [76000140](76000140/README.md) | Congregational Church of Chelsea | Chelsea | `e26a8cdc-7904-4d62-8192-cb7d0a29ed9e` | held | HELD | 3.3 |
| [76000141](76000141/README.md) | Goshen Church | Bradford | `7f65e422-c4d6-47ba-901f-aab8c8f8a361` | held | HELD | 3.4 |
| [76000142](76000142/README.md) | Well River Graded School | Wells River | `66a644c2-7841-4af9-b044-01eabe6e0d92` | held | HELD | 3.2 |
| [80000337](80000337/README.md) | Newton, Marvin, House | Brookfield Center | `fbdb237d-81af-4a95-a9ce-a80cdd11fc81` | held | HELD | 3.4 |
| [82001703](82001703/README.md) | Stratton's Inn | Brookfield | `17da1414-311e-48a3-8151-ad96d5d6abd7` | held | HELD | 3.2 |
| [83003213](83003213/README.md) | Newbury Town House | Newbury | `954553d5-1bd8-4938-8c70-f4965f39ada5` | held | HELD | 3.1 |
| [84003466](84003466/README.md) | Peabody Library | Thetford | `c6a4db46-1c15-4970-8181-96538bc1c696` | finished | PASS | 3.6 |
| [85000568](85000568/README.md) | Kimball Public Library | Randolph | `f4c58288-fd57-4b7f-a7e7-242777479ee8` | finished | PASS | 3.6 |
| [88002656](88002656/README.md) | Waits River Schoolhouse | Waits River | `99070756-38db-4868-8a1e-b9434fca7227` | held | HELD | 3.4 |
| [92000094](92000094/README.md) | Hayward and Kibby Mill | Tunbridge | `d0562ba5-d3f3-4ce8-8c5c-4acc1f34eee8` | held | HELD | 3.1 |
| [92001489](92001489/README.md) | Post Mills Church | Thetford | `bfb588cc-ceb2-40a4-a87d-a96d025bb785` | finished | PASS | 3.5 |
| [94001448](94001448/README.md) | Ely Boston & Maine Railroad Depot | Fairlee | `a6d5f28b-a039-4e80-9d4e-3bb04574d636` | held | HELD | 3.1 |
| [98000906](98000906/README.md) | Fairlee Railroad Depot | Fairlee | `277ee325-89b9-45cd-83c6-78bfe20c0e1c` | held | HELD | 3.4 |

## Census refs without a sculpt script yet

- 02000029 Thetford Hill State Park — status unmatched, held: district: 2 contributing buildings; no single building footprint assigned (district-contributing modelling later)
- 02000280 Allis State Park — status unmatched, held: district: 3 contributing buildings; no single building footprint assigned (district-contributing modelling later)
- 03000892 Aloha Camp — status unmatched, held: district: 25 contributing buildings; no single building footprint assigned (district-contributing modelling later)
- 03000893 Aloha Hive Camp — status unmatched, held: district: 21 contributing buildings; no single building footprint assigned (district-contributing modelling later)
- 03000894 Lanakila Camp — status unmatched, held: district: 31 contributing buildings; no single building footprint assigned (district-contributing modelling later)
- 03000895 Camp Wyoda — status unmatched, held: district: 34 contributing buildings; no single building footprint assigned (district-contributing modelling later)
- 05001524 Camp Billings — status unmatched, held: district: 18 contributing buildings; no single building footprint assigned (district-contributing modelling later)
- 07000692 Foundry Bridge — status unmatched, held: structure: tier S, never forced into a building footprint.
- 10000878 Bridge 22 — status unmatched, held: structure: tier S, never forced into a building footprint.
- 74000236 Braley Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint.
- 74000237 Brookfield Village Historic District — status unmatched, held: district: 11 contributing buildings; no single building footprint assigned (district-contributing modelling later)
- 74000238 Cilley Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint.
- 74000239 Flint Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint.
- 74000240 Gifford Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint.
- 74000241 Howe Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint.
- 74000242 Kingsbury Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint.
- 74000243 Mill Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint. Duplicate GERS claim: top candidate d0562ba5 is the Hayward and Kibby Mill building (92000094) and was assigned there; bridge own named footprint 826cba1f noted but structures never forced.
- 74000244 Moxley Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint.
- 74000245 Randolph Center Historic District — status unmatched, held: district: 34 contributing buildings; no single building footprint assigned (district-contributing modelling later)
- 74000246 Strafford Village Historic District — status unmatched, held: district: 30 contributing buildings; no single building footprint assigned (district-contributing modelling later)
- 74000247 Thetford Center Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint.
- 74000248 Union Village Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint.
- 74000327 Larkin Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint.
- 75000142 Bradford Village Historic District — status unmatched, held: district: 81 contributing buildings; no single building footprint assigned (district-contributing modelling later)
- 75000143 Depot Square Historic District — status unmatched, held: district: 34 contributing buildings; no single building footprint assigned (district-contributing modelling later)
- 77000099 Chase, Elwin, House — status unmatched, held: building: nearest candidate 201.5m (score 0), no name/address convergence; 35x20ft house+ell not identifiable in supplied Overture extract; not forced. Nomination read (2.5-story, gable to road, Rufus Porter murals).
- 78000237 Wildwood Hall — status unmatched, held: building: no candidate returned in supplied Overture extract; Wildwood Hall/Kjellerup House not forced. Nomination read (2.5-story stone/shingle Queen Anne, turret, gambrel ell).
- 79000224 Whitcomb, Harlie, Farm — status unmatched, held: building/farm complex: polygon-overlap candidates are small outbuildings 57-104m north; dominant octagon barn (30ft walls, ~390m2) has no matching footprint and house identity among candidates is not defensible; not forced. Nomination read.
- 83003211 Bayley Historic District — status unmatched, held: district: 12 contributing buildings; no single building footprint assigned (district-contributing modelling later)
- 83003212 Chelsea Village Historic District — status unmatched, held: district: 126 contributing buildings; no single building footprint assigned (district-contributing modelling later)
- 83003214 Newbury Village Historic District — status unmatched, held: district: 93 contributing buildings; no single building footprint assigned (district-contributing modelling later)
- 83003215 Oxbow Historic District — status unmatched, held: district: 17 contributing buildings; no single building footprint assigned (district-contributing modelling later)
- 83003216 South Newbury Village Historic District — status unmatched, held: district: 12 contributing buildings; no single building footprint assigned (district-contributing modelling later)
- 83003217 Wells River Village Historic District — status unmatched, held: district: 84 contributing buildings; no single building footprint assigned (district-contributing modelling later)
- 83003218 West Newbury Village Historic District — status unmatched, held: district: 17 contributing buildings; no single building footprint assigned (district-contributing modelling later)
- 88002134 Thetford Hill Historic District — status unmatched, held: district: 41 contributing buildings; no single building footprint assigned (district-contributing modelling later)
- 90000796 Mari-Castle — status unmatched, held: district: 3 contributing buildings; no single building footprint assigned (district-contributing modelling later)
- 93000240 May, Asa, House — status unmatched, held: district: 3 contributing buildings; no single building footprint assigned (district-contributing modelling later)
- 94000635 Tunbridge Village Historic District — status unmatched, held: district: 83 contributing buildings; no single building footprint assigned (district-contributing modelling later)
- 98000220 Thetford Center Historic District — status unmatched, held: district: 50 contributing buildings; no single building footprint assigned (district-contributing modelling later)
