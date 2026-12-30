# Weston County, Wyoming — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `wyoming-weston-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 6 · sculpt scripts: 4 · packages built: 4 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 6, "finished": 2, "held": 2, "queued": 0, "unmatched": 2, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [01000930](01000930/README.md) | Weston County Courthouse | Newcastle | `fd827add-04d5-4d84-bb7c-b1bfdf573f59` | finished | PASS | 3.6 |
| [80004058](80004058/README.md) | Cambria Casino | Newcastle | `58843799-0766-483b-8b27-9dd7d4ce4b00` | held | HELD | 3.4 |
| [87000791](87000791/README.md) | US Post Office--Newcastle Main | Newcastle | `70296b10-bc21-4a37-8fdc-1c44c72900cf` | finished | PASS | 3.8 |
| [94000680](94000680/README.md) | Wyoming Army National Guard Cavalry Stable | Newcastle | `2d8fd9dd-dc30-468b-9531-72cbb610ad81` | held | HELD | 3.3 |

## Census refs without a sculpt script yet

- 08001061 Newcastle Commercial District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 69000198 Jenney Stockade Site — status unmatched, held: site: tier S, never forced into a building footprint
