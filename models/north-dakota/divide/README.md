# Divide County, North-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-dakota-divide-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 5 · sculpt scripts: 4 · packages built: 4 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 5, "finished": 2, "held": 2, "queued": 0, "unmatched": 1, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [10000423](10000423/README.md) | Travelers Hotel | Noonan | `c45575e2-a2ca-4e5e-bc84-3c07c20a9100` | held | HELD | 3.2 |
| [10000997](10000997/README.md) | Alkabo School | Divide | `21f86a85-db7a-42cd-9fdf-11e7d171d48e` | finished | PASS | 3.7 |
| [80002910](80002910/README.md) | Divide County Courthouse | Crosby | `602a8310-d6b6-4ec6-917e-5245ef4d596a` | finished | PASS | 3.6 |
| [86002743](86002743/README.md) | Nielsen, Niels, Fourteen-Side Barn Farm | Noonan | `a10e4da5-0766-4a12-ab4e-5a86f002a093` | held | HELD | 3.3 |

## Census refs without a sculpt script yet

- 14000587 U.S. Inspection Station--Ambrose, North Dakota — status unmatched, held: no defensible footprint: nomination UTM easting 910655 erroneous (impossible); corrected 610655 puts station at Ambrose border (-103.487,48.997) with no Overture building within 800m; census point -99.399 derived from typo, candidates there rejected
