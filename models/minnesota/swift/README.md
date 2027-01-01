# Swift County, Minnesota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `minnesota-swift-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 9 · sculpt scripts: 7 · packages built: 7 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 9, "finished": 2, "held": 5, "queued": 0, "unmatched": 2, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [11000469](11000469/README.md) | Gethsemane Episcopal Church | Appleton | `3920c746-49aa-4375-b49d-4ec354a70d29` | held | HELD | 2.9 |
| [77000770](77000770/README.md) | Appleton City Hall | Appleton | `21beea33-27da-4b1a-bce5-1ceb41cf9d4b` | held | HELD | 2.8 |
| [77000771](77000771/README.md) | Swift County Courthouse | Benson | `a5d7377a-5b64-42a1-9ab6-1a87d0e94c0b` | finished | PASS | 3.5 |
| [85001752](85001752/README.md) | Murdock, Sabin S., House | Murdock | `a48dac62-cc8e-4a87-92af-7933d9265320` | held | HELD | 2.9 |
| [85001753](85001753/README.md) | Church of St. Francis Xavier--Catholic | Benson | `95594c6c-2719-4510-a815-553fc7544e0d` | held | HELD | 3.3 |
| [85001761](85001761/README.md) | Christ Church--Episcopal | Benson | `f76b5d94-a877-4a4e-bdf4-e0df3fc4d582` | held | HELD | 3.2 |
| [85001768](85001768/README.md) | Church of St. Bridget--Catholic | DeGraff | `e59be87a-f5f9-4f63-973f-f05275dcf0c8` | finished | PASS | 3.8 |

## Census refs without a sculpt script yet

- 85001989 Uytendale, Christian F., Farmstead — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 89001666 Monson Lake State Park CCC/WPA/Rustic Style Historic Resources — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
