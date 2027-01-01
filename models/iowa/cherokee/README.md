# Cherokee County, Iowa — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `iowa-cherokee-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 8 · sculpt scripts: 5 · packages built: 5 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 8, "finished": 1, "held": 4, "queued": 0, "unmatched": 3, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100004427](100004427/README.md) | Gillette, Guy M. and Rose (Freeman), House | Cherokee | `382e4026-f44d-48d2-a55d-8bde5eea313f` | held | HELD | 3.2 |
| [100004428](100004428/README.md) | Boughton, Lemuel C. and Mary (Vaughn), House | Cherokee | `74d58aa4-1a88-44a2-87e2-40af70b65bc0` | held | HELD | 2.9 |
| [100004429](100004429/README.md) | Seaman, Roy C. and Lena (Johnson), House | Cherokee | `9f6c9c63-13eb-412b-96ee-e2b712a5b4d6` | held | HELD | 2.9 |
| [85000773](85000773/README.md) | Cherokee Public Library | Cherokee | `58530b0f-0fb8-4da7-8a7e-0cb660a62468` | held | HELD | 3.2 |
| [97000963](97000963/README.md) | Lewis Hotel | Cherokee | `1a6166a4-7d77-4d60-b952-76118b473c06` | finished | PASS | 3.6 |

## Census refs without a sculpt script yet

- 05000903 Cherokee Commercial Historic District — status unmatched, held: district: census only, contributing buildings not individually matched this run
- 90001308 Illinois Central Railroad Yard--Cherokee — status unmatched, held: district: census only, contributing buildings not individually matched this run
- 98000811 Mill Creek Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
