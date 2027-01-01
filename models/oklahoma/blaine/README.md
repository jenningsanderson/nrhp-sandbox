# Blaine County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-blaine-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 18 · sculpt scripts: 6 · census refs without sculpt: 12
- Index counts: `{"entries": 18, "finished": 0, "held": 6, "queued": 0, "unmatched": 12, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [09000213](09000213/README.md) | United States Post Office Watonga | Watonga | `b8e70412-ddba-4574-a72a-7f2254b0c706` | held | HELD | 2.7 |
| [100010776](100010776/README.md) | Okeene Service Station (Additional Documentation) | Okeene | `b567e09f-620c-48c1-986c-37232aea1a64` | held | HELD | 2.2 |
| [76001555](76001555/README.md) | Okeene Flour Mill | Okeene | `f04d75f7-caaf-4693-a255-32a6ce78cf00` | held | HELD | 2.7 |
| [84002972](84002972/README.md) | Blaine County Courthouse | Watonga | `4fd6d245-e886-489d-9a60-d284ac5fd7a2` | held | HELD | 2.8 |
| [89001963](89001963/README.md) | Gillespie Building | Geary | `bf8690fb-e3e4-4839-bf36-8116328c76e2` | held | HELD | 2.6 |
| [96000491](96000491/README.md) | Noble Hotel | Watonga | `76562618-2f7b-408c-9f62-b73d2804fe7e` | held | HELD | 3.1 |

## Census refs without a sculpt script yet

- 00001040 Sooner Co-op Association Elevator (West) — status unmatched, held: structure: tier S, never forced into a building footprint
- 13000073 Acre Family Barn — status unmatched, held: no candidate footprint within 300m of NRHP point
- 70000527 Cantonment — status unmatched, held: site: tier S, never forced into a building footprint
- 71000658 Chisholm, Jesse, Grave Site — status unmatched, held: site: tier S, never forced into a building footprint
- 73001555 Ferguson, Thompson Benton, House — status unmatched, held: no candidate footprint within 300m of NRHP point
- 83002073 Cronkhite Ranch House — status unmatched, held: no candidate footprint within 300m of NRHP point
- 83002074 Old Plant Office Building, U.S. Gypsum Co. — status unmatched, held: no candidate footprint within 300m of NRHP point
- 83002075 Old Salt Works — status unmatched, held: site: tier S, never forced into a building footprint
- 83002076 Shinn Family Barn — status unmatched, held: no defensible footprint: nearest candidate 151.1m score 0.0
- 83002077 Wagner, J. H., House — status unmatched, held: no defensible footprint: nearest candidate 39.6m score 0.4
- 89001965 Public Water Trough — status unmatched, held: structure: tier S, never forced into a building footprint
- 94000491 Watonga Armory — status unmatched, held: no defensible footprint: nearest candidate 317.9m score 0.0
