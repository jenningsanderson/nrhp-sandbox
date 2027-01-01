# Wadena County, Minnesota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `minnesota-wadena-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 4, "finished": 0, "held": 3, "queued": 0, "unmatched": 1, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [88003010](88003010/README.md) | Commercial Hotel | Wadena | `614aafbe-a1b4-4867-99f4-13622c9b00fc` | held | HELD | 2.7 |
| [88003012](88003012/README.md) | Northern Pacific Passenger Depot | Wadena | `0f77cbaf-a160-4f0b-a213-0ddb36047630` | held | HELD | 3.1 |
| [88003228](88003228/README.md) | Wadena Fire and City Hall | Wadena | `d9763b11-7429-4c4e-b001-d5e1dc757318` | held | HELD | 2.3 |

## Census refs without a sculpt script yet

- 88003227 Peterson-Biddick Seed and Feed Company — status unmatched, held: no defensible footprint: nearest candidate 168.7m score 0.0
