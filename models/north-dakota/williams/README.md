# Williams County, North-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-dakota-williams-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 7 · sculpt scripts: 6 · packages built: 6 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 7, "finished": 2, "held": 4, "queued": 0, "unmatched": 1, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [11000413](11000413/README.md) | Williston High School | Williston | `96a0e11e-2fd7-4eaf-92da-22dab07db44d` | held | HELD | 2.9 |
| [16000442](16000442/README.md) | Creaser Building | Williston | `d0499c66-8ce2-4a1f-b2a5-4433297ef95d` | held | HELD | 2.9 |
| [78001997](78001997/README.md) | Ray Opera House | Ray | `abecd2b3-ee9e-4461-a40c-0dcde95e4f9d` | held | HELD | 2.9 |
| [79001777](79001777/README.md) | James Memorial Library | Williston | `636edad3-edee-42a7-a728-5ada2309447d` | finished | PASS | 3.6 |
| [79003729](79003729/README.md) | Old US Post Office | Williston | `59c33284-827c-4010-86c1-35716bdb8e90` | held | HELD | 3.0 |
| [85000787](85000787/README.md) | Old Armory | Williston | `3a69b749-4be5-4715-8b77-cd9b8c806244` | finished | PASS | 3.5 |

## Census refs without a sculpt script yet

- 75001308 Fort Buford State Historic Site — status unmatched, held: site tier S: Fort Buford State Historic Site, census only, complex/district-contributing later
