# Lewis County, Washington — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `washington-lewis-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 33 · sculpt scripts: 16 · packages built: 16 · package failures: 0 · census refs without sculpt: 17
- Index counts: `{"entries": 33, "finished": 6, "held": 10, "queued": 0, "unmatched": 17, "publishableRefs": 6}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [05000922](05000922/README.md) | Hubbard Bungalow | Centralia | `cff7cc8d-940f-4308-bd1b-bf484f78019d` | held | HELD | [{'label': 'Initial', 'scores': 'massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.30'}, {'label': 'Final', 'scores': 'massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.30'}, {'label': 'Judge table', 'scores': '2.5 / 3.5 / 3.5 / 3.5 / 3.5 / 3.30 (footprint/massing/roof/facade/identity/mean)'}] |
| [100012691](100012691/README.md) | Cascade School | Chehalis | `b6d21810-bce0-4747-951c-19df35f9e1cf` | held | HELD | [{'label': 'Initial', 'scores': 'massing 2.5, openings 2.5, features 2.0, materials 2.5, footprint fit 3.0, mean 2.50'}, {'label': 'Final', 'scores': 'massing 2.5, openings 2.5, features 2.5, materials 2.5, footprint fit 3.0, mean 2.60'}, {'label': 'Judge table', 'scores': '3.0 / 2.5 / 2.5 / 2.5 / 2.5 / 2.60 (footprint/massing/roof/facade/identity/mean)'}] |
| [14000501](14000501/README.md) | Lewis County Courthouse | Chehalis | `5f8bec6e-00aa-415b-a3e8-d0fef32ca37d` | finished | PASS | [{'label': 'Initial', 'scores': 'massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.5, mean 3.40'}, {'label': 'Final', 'scores': 'massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50'}, {'label': 'Judge table', 'scores': '3.5 / 3.5 / 3.5 / 3.5 / 3.5 / 3.50 (footprint/massing/roof/facade/identity/mean)'}] |
| [73001882](73001882/README.md) | Claquato Church | Claquato | `b5529c68-2492-4ea4-8741-d8061e5cf01a` | finished | PASS | [{'label': 'Initial', 'scores': 'massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50'}, {'label': 'Final', 'scores': 'massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50'}, {'label': 'Judge table', 'scores': '3.5 / 3.5 / 3.5 / 3.5 / 3.5 / 3.50 (footprint/massing/roof/facade/identity/mean)'}] |
| [75001861](75001861/README.md) | McFadden, O. B., House | Chehalis | `7c3542d3-1184-42e2-bfb4-1a9d99ac9d0d` | held | HELD | [{'label': 'Initial', 'scores': 'massing 3.5, openings 3.5, features 3.5, materials 3.0, footprint fit 2.5, mean 3.20'}, {'label': 'Final', 'scores': 'massing 3.5, openings 3.5, features 3.5, materials 3.0, footprint fit 2.5, mean 3.20'}, {'label': 'Judge table', 'scores': '2.5 / 3.5 / 3.5 / 3.5 / 3.0 / 3.20 (footprint/massing/roof/facade/identity/mean)'}] |
| [76001897](76001897/README.md) | Olsen, Ben, House | Vader | `2378ff52-8280-43be-80c2-436212a5343b` | finished | PASS | [{'label': 'Initial', 'scores': 'massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50'}, {'label': 'Final', 'scores': 'massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50'}, {'label': 'Judge table', 'scores': '3.5 / 3.5 / 3.5 / 3.5 / 3.5 / 3.50 (footprint/massing/roof/facade/identity/mean)'}] |
| [77001345](77001345/README.md) | Borst, Joseph, House | Centralia | `44192601-1426-43d3-ac0b-7ac445adfb1b` | held | HELD | [{'label': 'Initial', 'scores': 'massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 2.5, mean 3.20'}, {'label': 'Final', 'scores': 'massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.30'}, {'label': 'Judge table', 'scores': '2.5 / 3.5 / 3.5 / 3.5 / 3.5 / 3.30 (footprint/massing/roof/facade/identity/mean)'}] |
| [80004006](80004006/README.md) | Olympic Club Saloon | Centralia | `7b3ff8da-96fd-4ef9-a862-6fb4614f1e8c` | held | HELD | [{'label': 'Initial', 'scores': 'massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 2.0, mean 3.10'}, {'label': 'Final', 'scores': 'massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 2.0, mean 3.10'}, {'label': 'Judge table', 'scores': '2.0 / 3.0 / 3.5 / 3.5 / 3.5 / 3.10 (footprint/massing/roof/facade/identity/mean)'}] |
| [86000815](86000815/README.md) | North Fork Guard Station No. 1142 | Randle | `052efa42-b11c-4e3d-921b-7989dc398a89` | held | HELD | [{'label': 'Initial', 'scores': 'massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.0, mean 3.30'}, {'label': 'Final', 'scores': 'massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.40'}, {'label': 'Judge table', 'scores': '3.0 / 3.5 / 3.5 / 3.5 / 3.5 / 3.40 (footprint/massing/roof/facade/identity/mean)'}] |
| [86003375](86003375/README.md) | Birge, George E., House | Centralia | `60417f48-2f59-4d0d-9b82-29d07e774ef8` | finished | PASS | [{'label': 'Initial', 'scores': 'massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50'}, {'label': 'Final', 'scores': 'massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50'}, {'label': 'Judge table', 'scores': '3.5 / 3.5 / 3.5 / 3.5 / 3.5 / 3.50 (footprint/massing/roof/facade/identity/mean)'}] |
| [88000608](88000608/README.md) | Centralia Union Depot | Centralia | `67e4b4f8-4d9f-40d2-b2c9-0a4cf9a59ecf` | finished | PASS | [{'label': 'Initial', 'scores': 'massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.40'}, {'label': 'Final', 'scores': 'massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50'}, {'label': 'Judge table', 'scores': '3.5 / 3.5 / 3.5 / 3.5 / 3.5 / 3.50 (footprint/massing/roof/facade/identity/mean)'}] |
| [91000189](91000189/README.md) | Three Lakes Patrol Cabin | Ohanapecosh | `5ac97082-596a-461c-807d-a02911ec802a` | held | HELD | [{'label': 'Initial', 'scores': 'massing 2.5, openings 3.0, features 2.5, materials 3.0, footprint fit 2.5, mean 2.70'}, {'label': 'Final', 'scores': 'massing 2.5, openings 3.0, features 3.0, materials 3.0, footprint fit 2.5, mean 2.80'}, {'label': 'Judge table', 'scores': '2.5 / 2.5 / 3.0 / 3.0 / 3.0 / 2.80 (footprint/massing/roof/facade/identity/mean)'}] |
| [91000640](91000640/README.md) | US Post Office--Centralia Main | Centralia | `de4f58eb-0caa-491b-891a-2890ab64c3d4` | held | HELD | [{'label': 'Initial', 'scores': 'massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 2.5, mean 3.20'}, {'label': 'Final', 'scores': 'massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.30'}, {'label': 'Judge table', 'scores': '2.5 / 3.5 / 3.5 / 3.5 / 3.5 / 3.30 (footprint/massing/roof/facade/identity/mean)'}] |
| [91000641](91000641/README.md) | US Post Office--Chehalis Main | Chehalis | `4ef26f33-1f43-4bc4-b0b2-bf8c362d65f0` | finished | PASS | [{'label': 'Initial', 'scores': 'massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50'}, {'label': 'Final', 'scores': 'massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50'}, {'label': 'Judge table', 'scores': '3.5 / 3.5 / 3.5 / 3.5 / 3.5 / 3.50 (footprint/massing/roof/facade/identity/mean)'}] |
| [91001497](91001497/README.md) | St. Helens Hotel | Chehalis | `9293d417-be05-41fa-8a8d-42935e6d772b` | held | HELD | [{'label': 'Initial', 'scores': 'massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.0, mean 3.30'}, {'label': 'Final', 'scores': 'massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.40'}, {'label': 'Judge table', 'scores': '3.0 / 3.5 / 3.5 / 3.5 / 3.5 / 3.40 (footprint/massing/roof/facade/identity/mean)'}] |
| [97001407](97001407/README.md) | Chehalis Downtown Historic District | Chehalis | `65e1ea52-6393-4279-913b-8384d988f4b8` | held | HELD | [{'label': 'Initial', 'scores': 'massing 3.0, openings 3.5, features 3.0, materials 3.5, footprint fit 2.5, mean 3.10'}, {'label': 'Final', 'scores': 'massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.20'}, {'label': 'Judge table', 'scores': '2.5 / 3.0 / 3.5 / 3.5 / 3.5 / 3.20 (footprint/massing/roof/facade/identity/mean)'}] |

## Census refs without a sculpt script yet

- 03000162  — status unmatched, held: —
- 03000164  — status unmatched, held: —
- 04001007  — status unmatched, held: —
- 74001967  — status unmatched, held: —
- 74001968  — status unmatched, held: —
- 75001862  — status unmatched, held: —
- 86000813  — status unmatched, held: —
- 86000816  — status unmatched, held: —
- 86001067  — status unmatched, held: —
- 87001335  — status unmatched, held: —
- 87001456  — status unmatched, held: —
- 91000203  — status unmatched, held: —
- 91000204  — status unmatched, held: —
- 91001721  — status unmatched, held: —
- 91001781  — status unmatched, held: —
- 91001782  — status unmatched, held: —
- 96000841  — status unmatched, held: —
