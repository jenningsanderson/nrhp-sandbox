# Big Horn County, Wyoming — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `wyoming-big-horn-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 16 · sculpt scripts: 9 · packages built: 9 · package failures: 0 · census refs without sculpt: 7
- Index counts: `{"entries": 16, "finished": 3, "held": 6, "queued": 0, "unmatched": 7, "publishableRefs": 3}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [08001304](08001304/README.md) | Hyart Theater | Lovell | `97aa1de3-5f6c-4613-80a2-5e7d4d7c1f63` | held | HELD | 3.3 |
| [09001110](09001110/README.md) | Carey Block | Greybull | `17c21fff-eefc-49ca-a87e-275154e4482a` | held | HELD | 3.3 |
| [100007266](100007266/README.md) | Shell Community Hall | Shell | `bb23ada1-3c36-4583-b5ef-11344a74c150` | held | HELD | 2.8 |
| [14000386](14000386/README.md) | American Legion Hall, Post 32 | Greybull | `1de664f0-8c12-409d-a027-652f5e4e14d6` | finished | PASS | 3.7 |
| [76001948](76001948/README.md) | Basin Republican-Rustler Printing Building | Basin | `d47a2f9c-b850-4d5a-b22d-27a362f0519b` | held | HELD | 3.1 |
| [85000247](85000247/README.md) | Lower Shell School House | Greybull | `04fbf176-d465-4e56-bc5c-4c23b08f15e0` | held | HELD | 3.2 |
| [87000779](87000779/README.md) | US Post Office--Basin Main | Basin | `26368791-7913-46a8-955d-cf9a18a89a7f` | finished | PASS | 3.6 |
| [87000780](87000780/README.md) | US Post Office--Greybull Main | Greybull | `ba2d4a73-1680-4bee-a4c7-d9e3f37d8d1f` | finished | PASS | 3.6 |
| [92000836](92000836/README.md) | M L Ranch | Lovell | `8bd167da-24d9-4f16-a6e8-e989c8be07f0` | held | HELD | 3.4 |

## Census refs without a sculpt script yet

- 100001955 Schunk Lodge — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 75001900 Bridger Immigrant Road-Dry Creek Crossing — status unmatched, held: site: tier S, never forced into a building footprint
- 85000412 EJP County Line Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 85000413 EJZ Bridge over Shoshone River — status unmatched, held: structure: tier S, never forced into a building footprint
- 85000414 Rairden Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 85000415 EJE Bridge over Shell Creek — status unmatched, held: structure: tier S, never forced into a building footprint
- 92000285 Big Horn Academy Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
