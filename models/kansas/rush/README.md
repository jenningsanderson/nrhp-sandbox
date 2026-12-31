# Rush County, Kansas — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `kansas-rush-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 6 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 6, "finished": 1, "held": 2, "queued": 0, "unmatched": 3, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [08001352](08001352/README.md) | Lone Star School, District 64 | Bison | `f14226eb-dc80-412a-9660-75796fa0351e` | held | HELD | [{'label': 'Final', 'scores': '3.5/4/3.5/4/2 = 3.4'}] |
| [12000869](12000869/README.md) | Miller Farmstead | La Crosse | `cfe7fd9b-0102-49f5-a6f2-63dbeaf07d69` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/4/3 = 3.40'}] |
| [72000524](72000524/README.md) | Rush County Courthouse | La Crosse | `01ec16d0-d414-4531-b9ba-48521a6195c1` | finished | PASS | 4.0 |

## Census refs without a sculpt script yet

- 14000120 Sand Creek Tributary Stone Arch Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 85001435 Walnut Creek Tributary Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 86003355 Rush County Line Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
