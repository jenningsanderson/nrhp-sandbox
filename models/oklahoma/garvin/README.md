# Garvin County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-garvin-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 12 · sculpt scripts: 8 · census refs without sculpt: 4
- Index counts: `{"entries": 12, "finished": 2, "held": 6, "queued": 0, "unmatched": 4, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [01000659](01000659/README.md) | First National Bank Building | Stratford | `9ee5380c-8008-4bfb-a4cd-89f1dbd20a57` | held | HELD | 3.0 |
| [04001333](04001333/README.md) | Antioch Dependent School District #15 | Elmore City | `83cb424a-baea-4cf1-9ed4-6a3fe35af7ed` | held | HELD | 2.8 |
| [100001592](100001592/README.md) | Beaty School | Pauls Valley | `9c265a6a-29b8-4198-950c-753529e0bfb5` | held | HELD | 3.4 |
| [79001994](79001994/README.md) | Eskridge Hotel | Wynnewood | `2befdd04-50cb-4ba7-8b89-59ea0da8512a` | held | HELD | 2.9 |
| [82003684](82003684/README.md) | Hargis-Mitchell-Cochran House | Wynnewood | `8f4f9f8d-32f1-4fd0-8856-6c639b96dfae` | held | HELD | 2.9 |
| [83002086](83002086/README.md) | Moore-Settle House | Wynnewood | `84d920bb-ae27-40b4-a325-44d5f949f32b` | finished | PASS | 3.5 |
| [85002758](85002758/README.md) | Garvin County Courthouse | Pauls Valley | `8ddf53d3-f484-4058-83d8-97bdfad89abe` | finished | PASS | 3.6 |
| [86000863](86000863/README.md) | Santa Fe Depot of Lindsay | Lindsay | `44e80cf9-a072-434c-aa36-e0f5093363d9` | held | HELD | 3.0 |

## Census refs without a sculpt script yet

- 70000533 Initial Point — status unmatched, held: object: tier S, never forced into a building footprint
- 70000534 Erin Springs Mansion — status unmatched, held: no defensible footprint: nearest candidate 45.6m score 0.0
- 72001064 Fort Arbuckle Site — status unmatched, held: site: tier S, never forced into a building footprint
- 79001993 Pauls Valley Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
