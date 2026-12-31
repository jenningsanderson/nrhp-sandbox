# White Pine County, Nevada — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `nevada-white_pine-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 21 · sculpt scripts: 12 · census refs without sculpt: 9
- Index counts: `{"entries": 21, "finished": 0, "held": 12, "queued": 0, "unmatched": 9, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [05001122](05001122/README.md) | US Post Office, Ely, Nevada | Ely | `eaeda9db-5118-4043-9566-471742ae54b6` | held | HELD | 2.5 |
| [100002071](100002071/README.md) | Ely City Hall and Fire Station | Ely | `3f61f9a7-17be-4bb5-a9d9-a725dfa26346` | held | HELD | 2.8 |
| [100003200](100003200/README.md) | Lund Grade School | Lund | `68a6d7b1-e861-464d-863a-7170a750153c` | held | HELD | 2.7 |
| [15000010](15000010/README.md) | Nevada Northern Railway--McGill Depot | McGill | `c3afd6bc-4084-40d8-a7ae-7a02a197d128` | held | HELD | 3.3 |
| [75000180](75000180/README.md) | Rhodes Cabin | Baker | `d9070f76-701b-46b2-900e-fcde8818164d` | held | HELD | 3.0 |
| [84002082](84002082/README.md) | East Ely Depot | East Ely | `9dc5d578-a728-4551-9850-17fac1203aba` | held | HELD | 3.1 |
| [86001958](86001958/README.md) | White Pine County Courthouse | Ely | `13b43bd6-7454-42cb-8b2d-f3c720f2d1f2` | held | HELD | 3.1 |
| [93000685](93000685/README.md) | Ely L. D. S. Stake Tabernacle | Ely | `0baa75d3-3042-47cb-b2d0-71d01041267a` | held | HELD | 2.9 |
| [93000691](93000691/README.md) | Central Theater | Ely | `54810ced-9205-4d61-b219-63d7e0113e65` | held | HELD | 3.1 |
| [93000692](93000692/README.md) | Capital Theater | Ely | `d828336d-d959-4b49-ae8c-e313dc411599` | held | HELD | 1.9 |
| [94001404](94001404/README.md) | American Legion Hall | McGill | `7c8a0a76-2bea-4800-8c12-23cfa3e08c81` | held | HELD | 3.1 |
| [97001301](97001301/README.md) | McGill Drug Store | McGill | `c41d23d3-f72c-4310-abf4-f5eb9fc7079a` | held | HELD | 3.1 |

## Census refs without a sculpt script yet

- 66000460 Fort Ruby — status unmatched, held: no candidates; ruins
- 71000491 Ward Charcoal Ovens — status unmatched, held: structure: tier S, never forced into a building footprint
- 72000768 Fort Schellbourne — status unmatched, held: site: tier S, never forced into a building footprint
- 75000181 Lehman Orchard and Aqueduct — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 77001544 Fort Schellbourne (Boundary Increase) — status unmatched, held: site: tier S, never forced into a building footprint
- 93000693 Nevada Northern Railway East Ely Yards and Shops — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 95001224 Baker Ranger Station — status unmatched, held: nearest plausible 27m score 13 fails match rule; multi-building complex
- 95001225 Johnson Lake Mine Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 96000584 Osceola (East) Ditch — status unmatched, held: structure: tier S, never forced into a building footprint
