# Roane County, West-Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-roane-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 7 · sculpt scripts: 0 · packages built: 0 · package failures: 0 · census refs without sculpt: 7
- Index counts: `{"entries": 7, "finished": 0, "held": 0, "queued": 1, "unmatched": 6, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|

## Census refs without a sculpt script yet

- 07000238 Chrystal Water and Power Company--Spencer Water and Ice Company — status unmatched, held: top match wrong size; second candidate 1fbbc7fd-a037-4f01-9719-ced7247b7d44 348m2 fits 82x42ft plant, needs reassignment before sculpt
- 100003669 McWhorter, Honorable Joseph Marcellus, House — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 100004284 Laurel Hill District School — status unmatched, held: no defensible footprint: nearest candidate 7.5m score 32.5
- 100012206 Spencer Commercial Historic District (Additional Documentation) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 16000315 Spencer Presbyterian Church — status unmatched, held: no defensible footprint: nearest candidate 7.5m score 32.5
- 89000182 Robey Theatre — status unmatched, held: no candidate footprint within 300m of NRHP point
- 99000289 Heck, Albert S., Mansion — status unmatched, held: no candidate footprint within 300m of NRHP point
