# Caddo County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-caddo-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 11 · sculpt scripts: 5 · census refs without sculpt: 6
- Index counts: `{"entries": 11, "finished": 3, "held": 2, "queued": 0, "unmatched": 6, "publishableRefs": 3}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [07001263](07001263/README.md) | First Baptist Church (Colored) | Anadarko | `4c36d0ef-c2e6-4da9-845c-4b3bee8c5b2e` | finished | PASS | 3.7 |
| [100002874](100002874/README.md) | Rock Island Passenger Station | Anadarko | `cc2ce289-ce84-4429-8a2b-a9a3c968a420` | held | HELD | 3.2 |
| [72001060](72001060/README.md) | Apache State Bank | Apache | `0040bac1-1b0d-477e-9c3c-9bbdca5ef3a3` | finished | PASS | 3.7 |
| [82003669](82003669/README.md) | Amphlett Brothers Drug and Jewelry Store | Apache | `78e98cf9-42a0-4181-8aa0-a6dfcb4de7c2` | held | HELD | 3.1 |
| [94000479](94000479/README.md) | Anadarko Armory | Anadarko | `4d3879f8-2734-4c20-9326-5b08823f9171` | finished | PASS | 3.8 |

## Census refs without a sculpt script yet

- 03000878 Randlett Park — status unmatched, held: site: tier S, never forced into a building footprint
- 100005858 Bridgeport Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 70000528 Rock Mary — status unmatched, held: site: tier S, never forced into a building footprint
- 73001556 Fort Cobb Site — status unmatched, held: site: tier S, never forced into a building footprint
- 82005385 Anadarko Downtown Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 97000803 Provine Service Station — status unmatched, held: no candidate footprint within 300m of NRHP point
