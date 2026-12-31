# Emmons County, North-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-dakota-emmons-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 6 · sculpt scripts: 4 · packages built: 4 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 6, "finished": 1, "held": 3, "queued": 0, "unmatched": 2, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [85002982](85002982/README.md) | Emmons County Courthouse | Linton | `69eea802-5f29-4934-b343-ee62cad563ad` | held | HELD | 3.3 |
| [86002786](86002786/README.md) | Saints Peter and Paul Catholic Church Complex | Strasburg | `fa5d348f-5d34-4913-ac0d-86db1d8650c3` | finished | PASS | 3.6 |
| [93001102](93001102/README.md) | Welk, Ludwig and Christina, Homestead | Strasburg | `3ea8467f-f6c0-496f-ae14-8bbc956d4344` | held | HELD | 2.9 |
| [96000522](96000522/README.md) | Willows Hotel | Linton | `9b35ffce-7aa9-4a5e-a5af-b32182543612` | held | HELD | 3.2 |

## Census refs without a sculpt script yet

- 83001932 Goldade, Johannes, House — status unmatched, held: removed/demolished: NPS removal Dec 2016, ND SHPO removal of demolished property; census STATUS Removed; no model despite nearby farm footprints
- 83004066 St. Mary's Church Non-Contiguous Historic District — status unmatched, held: district: census only, never forced into a building footprint (St. Mary's Church Non-Contiguous Historic District)
