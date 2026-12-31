# Wells County, North-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-dakota-wells-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 8 · sculpt scripts: 4 · packages built: 4 · package failures: 0 · census refs without sculpt: 4
- Index counts: `{"entries": 8, "finished": 1, "held": 3, "queued": 0, "unmatched": 4, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100005273](100005273/README.md) | Harvey Power Plant | Harvey | `a4eaf0d4-534a-4f2c-9b82-7182d6c33453` | held | HELD | 3.2 |
| [100012550](100012550/README.md) | Harvey High School | Harvey | `a8746010-a07a-4f7f-9709-430f370b2a9e` | held | HELD | 3.0 |
| [77001036](77001036/README.md) | Beiseker Mansion | Fessenden | `f751d264-c713-4d66-8c17-af0c9fecec50` | finished | PASS | 3.5 |
| [77001037](77001037/README.md) | Wells County Courthouse | Fessenden | `04c1109f-fb6a-4246-989b-b2f17bfc1e6b` | held | HELD | 3.2 |

## Census refs without a sculpt script yet

- 01000674 Vang Evangelical Lutheran Church — status unmatched, held: unmatched: Vang Church extant but no defensible Overture footprint at nomination UTM/GIS point (nearest ML outlines are other Manfred buildings); no model
- 100001813 Manfred Historic District — status unmatched, held: district: Manfred Historic District census only, never forced into a building footprint
- 77001038 Hurd Round House — status unmatched, held: unmatched: Hurd Round House extant/restored but no Overture footprint within 500m of nomination coordinates; no model
- 91000073 Wells County Fairgrounds — status unmatched, held: district: Wells County Fairgrounds census only, never forced into a building footprint
