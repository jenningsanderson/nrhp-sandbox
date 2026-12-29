# Golden Valley County, Montana — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `montana-golden_valley-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 5 · sculpt scripts: 4 · packages built: 4 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 5, "finished": 4, "held": 1, "queued": 0, "publishableRefs": 4}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00001567](00001567/README.md) | Slayton Mercantile Co. | Lavina | `95f828d2-5249-4367-a090-a53e082d9952` | finished | finished | — |
| [05001377](05001377/README.md) | Adams Hotel | Lavina | `f12cb2ab-2e58-407d-a6ac-a12501f865ed` | finished | finished | — |
| [07001293](07001293/README.md) | Lavina State Bank | lavina | `0789a0cf-cac5-4038-82d1-bbba8975b407` | finished | finished | — |
| [82003171](82003171/README.md) | Grace Lutheran Church of Barber | Ryegate | `12fca804-d5b0-4c81-afd9-9a74ec97979c` | finished | finished | — |

## Census refs without a sculpt script yet

- 80002419  — status held, held: Six-structure ranch complex, no single defensible main footprint (prev screened, reconfirmed). Held census, no model file.
