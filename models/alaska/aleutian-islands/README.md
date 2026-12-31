# Aleutian Islands County, Alaska — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `alaska-aleutian-islands-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 15 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 13
- Index counts: `{"entries": 15, "finished": 1, "held": 1, "queued": 0, "unmatched": 13, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [70000112](70000112/README.md) | Church of the Holy Ascension | Unalaska | `5dfe8f5b-61e7-4ca1-9851-bbae2b623772` | held | HELD | 3.7 |
| [80000741](80000741/README.md) | St. John the Theologian Church | Perryville | `27cf2d7c-421e-4888-a1eb-59a835ad6091` | finished | PASS | 4.1 |

## Census refs without a sculpt script yet

- 66000156 Seal Island Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 78000513 Sitka Spruce Plantation — status unmatched, held: site: tier S, never forced into a building footprint
- 80000738 St. Alexander Nevsky Chapel — status unmatched, held: no defensible footprint: nearest candidate 38.2m is a 1102.9m2 / 59.6x18.4m cannery-scale building (wrong building, rejected); Akutan chapel not separately in Overture
- 80000739 Holy Resurrection Church — status unmatched, held: no candidate footprint within 300m of NRHP point (Belkofski church not in Overture)
- 80000740 St. Nicholas Church — status unmatched, held: no defensible footprint: nearest candidate 207.4m away, unnamed; Nikolski church not identifiable in Overture
- 80000742 St. Nicholas Chapel — status unmatched, held: no candidate footprint within 300m of NRHP point (Sand Point chapel not in Overture)
- 80000743 St. George the Great Martyr Orthodox Church — status unmatched, held: no candidate footprint within 300m of NRHP point (St. George church not in Overture)
- 80000744 Sts. Peter and Paul Church — status unmatched, held: no defensible footprint: nearest candidate 225.5m away; named candidate at 286.4m is Teacher's House (rejected); Sts. Peter and Paul Church not identifiable in Overture
- 85002729 Attu Battlefield and U.S. Army and Navy Airfields on Attu — status unmatched, held: site: tier S, never forced into a building footprint
- 85002732 Japanese Occupation Site, Kiska Island — status unmatched, held: site: tier S, never forced into a building footprint
- 85002733 Dutch Harbor Naval Operating Base and Fort Mears, U.S. Army — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 87000841 Adak Army Base and Adak Naval Operating Station — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 87001301 Cape Field at Fort Glenn (Umnak Island) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
