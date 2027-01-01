# Aitkin County, Minnesota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `minnesota-aitkin-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 10 · sculpt scripts: 8 · packages built: 8 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 10, "finished": 3, "held": 5, "queued": 0, "unmatched": 2, "publishableRefs": 3}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [82002923](82002923/README.md) | Aitkin County Courthouse and Jail | Aitkin | `9afa9ecb-3c98-4770-92fe-d80c663fa0c9` | held | HELD | 2.7 |
| [82002924](82002924/README.md) | Aitkin Carnegie Library | Aitkin | `8f7b96fb-4bfb-4d45-b493-c30f24103c0b` | finished | PASS | 3.8 |
| [82002925](82002925/README.md) | Casey, Patrick, House | Aitkin | `17ec30dd-aed0-4efb-9c56-5239f4260375` | held | HELD | 3.2 |
| [82002926](82002926/README.md) | Northern Pacific Depot | Aitkin | `88a664e0-4a77-4925-bffa-808f7e0060f3` | finished | PASS | 3.8 |
| [82002927](82002927/README.md) | Potter/Casey Company Building | Aitkin | `ec58ec2c-95ab-4335-a415-e295470e27b0` | finished | PASS | 3.6 |
| [82002928](82002928/README.md) | Bethelhem Lutheran Church | Aitkin | `58efa108-266e-4b8e-9a11-37676f7ae82d` | held | HELD | 3.5 |
| [82002929](82002929/README.md) | National Woodenware Company Superintendent's Residence | Hill City | `a9052fd1-a649-4af9-a59d-1dd4b214a945` | held | HELD | 3.6 |
| [82002930](82002930/README.md) | Arthyde Stone House | McGrath | `34dbc141-05ab-4a62-a9a9-06d304b4168d` | held | HELD | 2.8 |

## Census refs without a sculpt script yet

- 16000276 Pine-Hickory Lakes Roadside Parking Area — status unmatched, held: site: tier S, never forced into a building footprint
- 73000963 Savanna Portage — status unmatched, held: site: tier S, never forced into a building footprint
