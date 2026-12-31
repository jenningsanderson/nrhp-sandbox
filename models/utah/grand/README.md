# Grand County, Utah — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `utah-grand-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 20 · sculpt scripts: 4 · packages built: 4 · package failures: 0 · census refs without sculpt: 16
- Index counts: `{"entries": 20, "finished": 0, "held": 4, "queued": 0, "unmatched": 16, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [08000062](08000062/README.md) | Apache Motel | Moab | `c2d48c0f-21e1-4cdd-8f33-b75fecf79614` | held | HELD | [{'label': 'Final', 'scores': '4/2/2/2/5 = 3.00'}, {'label': 'Re-Judge', 'scores': '4/3/2/3/5 = 3.40'}] |
| [77001304](77001304/README.md) | Warner, Orlando W., House | Moab | `f91aa6b4-89ac-4cef-9f31-b02e9546d2dd` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3/3/4/2 = 3.00'}] |
| [80003907](80003907/README.md) | Moab LDS Church | Moab | `7f1a2acc-6051-481a-9104-820a8760ef14` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/3/2 = 2.60'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/2 = 2.80'}] |
| [93000416](93000416/README.md) | Star Hall | Moab | `68576327-ac01-48bc-892f-089e6352415f` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/3/2 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/2 = 2.80'}] |

## Census refs without a sculpt script yet

- 01000472 Shafer, John Henry, House — status unmatched, held: Shafer House (1884 crosswing adobe, restored 2002, west of 400 East by Grand County HS/Youth Garden) has no separate defensible footprint: top b78c0eee 2086m2 65x49m merged school/garden complex trace 14.8m SW rejected by size; east candidates 077b848e 94m2/3e6cfbd6 153m2 54-58m are across 400 East. No size-convergent trace on house lot in Overture 2026-12-16.0.
- 100002636 Johnson Ranch House — status unmatched, held: Johnson Ranch House (c.1906 single-cell random-rubble sandstone, Hastings Rd/Green River) has zero Overture candidates - remote stone cabin absent from Overture 2026-12-16.0. Photos not digitized; Section 7 read.
- 75000167 Wolfe Ranch Historical District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 76000207 Courthouse Wash Pictographs — status unmatched, held: site: tier S, never forced into a building footprint
- 78002661 Elk Mountain Mission Fort Site — status unmatched, held: site: tier S, never forced into a building footprint
- 80003906 Moab Cabin — status unmatched, held: Moab/Balsley Cabin (c.1893 single-story rough log, flat log/mud roof, ~20m2) has no defensible footprint: nearest 8e27da0d 113m2 house-scale 27.9m rejected by size, named Moab City Hall b49f58f1 1365m2 106m rejected by name/size; small cabin trace absent (incl. DUP-lot vicinity traces ambiguous 49-96m2).
- 80003908 Taylor, Arthur, House — status unmatched, held: Arthur Taylor House (1894-96 two-story T-plan brick, Moab Springs Ranch) has no defensible footprint: near traces are repeated 71m2 resort-cabin rectangles (cce94013 9.4m etc.) rejected by size/form, large f08836a6 373m2 rotated square 33m north ambiguous lodge/merged trace rejected; no T-plan house trace in Overture 2026-12-16.0.
- 82004124 Robidoux Inscription — status unmatched, held: site: tier S, never forced into a building footprint
- 82004125 Pinhook Battleground — status unmatched, held: site: tier S, never forced into a building footprint
- 84002179 Dewey Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001181 Old Spanish Trail — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001184 Julien Incription Panel — status unmatched, held: site: tier S, never forced into a building footprint
- 88001185 Ringhoffer Inscription — status unmatched, held: site: tier S, never forced into a building footprint
- 88001186 Rock House--Custodian's Residence — status unmatched, held: Rock House--Custodian's Residence (1941 coursed-rubble E-plan 60ft7x39ft, Arches VC) has no defensible footprint: Arches VC af2dd280 1889m2 412m rejected by name/size, south housing traces cd49a0e0 47m2/6bba9cd5 139m2 N-S/6b33ed58 313m2 row 83-111m rejected by orientation/size/cluster; house trace absent/merged in Overture 2026-12-16.0.
- 91000617 Julien, Denis, Inscription — status unmatched, held: site: tier S, never forced into a building footprint
- 94000366 Dalton Wells CCC Camp--Moab Relocation Center — status unmatched, held: site: tier S, never forced into a building footprint
