# Uinta County, Wyoming — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `wyoming-uinta-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 12 · sculpt scripts: 6 · packages built: 6 · package failures: 0 · census refs without sculpt: 6
- Index counts: `{"entries": 12, "finished": 0, "held": 6, "queued": 0, "unmatched": 6, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [05000708](05000708/README.md) | Union Pacific Railroad Complex (Machine Shop) | Evanston | `091f9eb4-4b79-4efb-8719-047f885a4792` | held | HELD | 3.6 |
| [100005191](100005191/README.md) | Black and Orange Cabins | Fort Bridger | `02e15a4f-8329-4e07-a649-a5b1e11ada88` | held | HELD | 2.6 |
| [77001385](77001385/README.md) | Uinta County Courthouse | Evanston | `a45dc557-0b45-4594-a0ed-57a796c40667` | held | HELD | 2.9 |
| [80004057](80004057/README.md) | St. Paul's Episcopal Church | Evanston | `5596cdbd-8f4e-417f-ae5a-f397b5785ab0` | held | HELD | 3.3 |
| [84003712](84003712/README.md) | Quinn, A. V., House | Evanston | `88e3aa8c-392e-4f71-a677-15fd35184385` | held | HELD | 2.9 |
| [87000790](87000790/README.md) | US Post Office--Evanston Main | Evanston | `85403614-cfb3-4685-97a7-05dbfcf8a6e2` | held | HELD | 3.3 |

## Census refs without a sculpt script yet

- 03000084 Wyoming State Insane Asylum — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 69000197 Fort Bridger — status unmatched, held: site: tier S, never forced into a building footprint
- 71000894 Piedmont Charcoal Kilns — status unmatched, held: site: tier S, never forced into a building footprint
- 83004307 Downtown Evanston Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85000441 ERT Bridge over Black's Fork — status unmatched, held: structure: tier S, never forced into a building footprint
- 85000685 Union Pacific Railroad Complex — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
