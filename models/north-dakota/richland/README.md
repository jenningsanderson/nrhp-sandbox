# Richland County, North-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-dakota-richland-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 12 · sculpt scripts: 8 · packages built: 8 · package failures: 0 · census refs without sculpt: 4
- Index counts: `{"entries": 12, "finished": 6, "held": 2, "queued": 0, "unmatched": 4, "publishableRefs": 6}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [77001028](77001028/README.md) | Post Office | Christine | `2a334194-ff96-4019-979b-42ced8562924` | finished | PASS | 3.5 |
| [80002926](80002926/README.md) | Richland County Courthouse | Wahpeton | `db121935-38f7-4c25-8322-1577daa88bf0` | held | HELD | 3.3 |
| [82001345](82001345/README.md) | South Wild Rice Church | Galchutt | `2959f8ce-d1d1-411f-be1f-0f4838c38573` | finished | PASS | 3.8 |
| [83001940](83001940/README.md) | Wahpeton Hospital | Wahpeton | `6efe9538-9cd0-4688-a0c4-9ecadf1c18fa` | finished | PASS | 3.5 |
| [84002770](84002770/README.md) | Red River Valley University | Wahpeton | `ae7014ba-30d7-447a-b6dd-eb8d75edb1af` | finished | PASS | 3.7 |
| [89001759](89001759/README.md) | US Post Office--Wahpeton | Wahpeton | `5cc9597a-bc63-48a2-a6e3-3f2c34f5fcd6` | finished | PASS | 3.6 |
| [89002303](89002303/README.md) | Leach Public Library | Wahpeton | `435fdaef-3990-41e7-85fd-c61eb0d4346a` | finished | PASS | 3.6 |
| [92001607](92001607/README.md) | St. Alban's Episcopal Church | Lidgerwood | `9e3b2c29-2393-4313-9e6c-99563eed4180` | held | HELD | 3.3 |

## Census refs without a sculpt script yet

- 08001367 Fort Abercrombie — status unmatched, held: site: census only, fort site/reconstructions not a single building footprint
- 77001027 Nelson's Grocery — status unmatched, held: unmatched tier B: 40x70ft grocery absent from Overture near point (nearest 23m is 66m2 shed-scale); demolished/no footprint
- 85002832 Bagg, Frederick A. and Sophia, Bonanza Farm — status unmatched, held: district: bonanza farm census only, contributing buildings not individually modelled
- 90001838 Adams--Fairview Bonanza Farm — status unmatched, held: unmatched tier B: bonanza farm complex, principal house not identifiable among footprints 250m+ from point
