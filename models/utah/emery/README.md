# Emery County, Utah — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `utah-emery-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 16 · sculpt scripts: 12 · packages built: 12 · package failures: 0 · census refs without sculpt: 4
- Index counts: `{"entries": 16, "finished": 0, "held": 12, "queued": 0, "unmatched": 4, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [02001040](02001040/README.md) | Lemmon, Leander, House | Huntington | `3c87ece3-e036-4cf7-9bed-46db262e0e72` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/4/4 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/2/2/4/4 = 3.00'}] |
| [78002657](78002657/README.md) | Castle Dale School | Castle Dale | `bb6f040f-e0f7-480e-ad6d-29eb1656f6c9` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/3/2 = 2.60'}, {'label': 'Re-Judge', 'scores': '3/3/2/3/2 = 2.60'}] |
| [78002658](78002658/README.md) | Ferron Presbyterian Church and Cottage | Ferron | `a36eba0a-a111-450a-898c-d83a9b9a7eb2` | held | HELD | [{'label': 'Final', 'scores': '3/2/3/3/2 = 2.60'}, {'label': 'Re-Judge', 'scores': '3/2/3/3/2 = 2.60'}] |
| [79002493](79002493/README.md) | Seeley, Justis Wellington II, House | Castle Dale | `363236bf-b4f7-41d9-ab59-129ded74cfe7` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/4/2 = 2.60'}, {'label': 'Re-Judge', 'scores': '3/2/2/4/2 = 2.60'}] |
| [79002495](79002495/README.md) | Huntington Roller Mill and Miller's House | Huntington | `75b78912-fbfd-453e-8e8d-a890089e2d48` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/3/2 = 2.40'}, {'label': 'Re-Judge', 'scores': '3/2/2/3/2 = 2.40'}] |
| [80003899](80003899/README.md) | Christensen, Paul C., House | Castle Dale | `0029c378-3921-4cfd-8263-616795080362` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/3/4 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/2/2/3/4 = 2.80'}] |
| [80003900](80003900/README.md) | Johansen, Peter, House | Castle Dale | `35b5da73-0371-4d42-86b1-bbce03ffa348` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/4/2 = 2.60'}, {'label': 'Re-Judge', 'scores': '3/2/2/4/2 = 2.60'}] |
| [80003902](80003902/README.md) | Larson, Lars Peter, House | Cleveland | `b4a3f5a1-8e73-4f90-99a0-1a0d8aed62d5` | held | HELD | [{'label': 'Final', 'scores': '2/2/2/3/2 = 2.20'}, {'label': 'Re-Judge', 'scores': '2/2/2/3/2 = 2.20'}] |
| [80003903](80003903/README.md) | Emery LDS Church | Emery | `dbb79fcc-9c39-4c45-88d3-9a74802647da` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/4/4 = 3.20'}, {'label': 'Re-Judge', 'scores': '3/2/3/4/4 = 3.20'}] |
| [85000261](85000261/README.md) | Huntington Tithing Granary | Huntington | `8f424ef4-7310-4383-a06e-1408aed83d03` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/3/2 = 2.40'}, {'label': 'Re-Judge', 'scores': '3/3/2/3/2 = 2.60'}] |
| [85000804](85000804/README.md) | Castle Dale High School Shop | Castle Dale | `c33d260b-7121-4cc1-a46f-cd70673a33c9` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/3/2 = 2.40'}, {'label': 'Re-Judge', 'scores': '3/2/2/3/2 = 2.40'}] |
| [88002998](88002998/README.md) | Green River Presbyterian Church | Green River | `bcf58ee4-178e-44bb-bc42-3fe265ce2b88` | held | HELD | [{'label': 'Final', 'scores': '2/2/2/4/2 = 2.40'}, {'label': 'Re-Judge', 'scores': '2/2/2/4/2 = 2.40'}] |

## Census refs without a sculpt script yet

- 100004394 Castle Dale Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 79002494 Singleton, Samuel, House — status unmatched, held: Nearest footprint 47.6 m is 41 m2 outbuilding; house-size candidates 196-367 m2 cluster 64-106 m east with no convergence to identify H-plan cottage.
- 80003901 Denver and Rio Grande Lime Kiln — status unmatched, held: structure: tier S, never forced into a building footprint
- 96000617 San Rafael Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
