# Sheridan County, Kansas — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `kansas-sheridan-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 2 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 2, "finished": 0, "held": 1, "queued": 0, "unmatched": 1, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [09000195](09000195/README.md) | Shafer Barn | Hoxie | `e145101c-63ae-4877-9cfc-33d91098e841` | held | PASS | [{'label': 'Final', 'scores': '4/4/4/4/3 = 3.80'}] |

## Census refs without a sculpt script yet

- 83000442 Pratt, John Fenton, Ranch — status unmatched, held: zero candidates, 7-building ranch polygon
