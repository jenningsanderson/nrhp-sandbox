# Miner County, South-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `south-dakota-miner-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 0 · packages built: 0 · package failures: 0 · census refs without sculpt: 4
- Index counts: `{"entries": 4, "finished": 0, "held": 0, "queued": 0, "unmatched": 4, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|

## Census refs without a sculpt script yet

- 06000460 Coughlin House — status unmatched, held: top candidate score 0.0 at 295 m below match bar (score>=34 or <=25 m with road/name convergence); no defensible footprint
- 14000033 Nansen Store — status unmatched, held: top candidate score 0.0 at 222 m below match bar (score>=34 or <=25 m with road/name convergence); no defensible footprint
- 85001353 Wheeler Hotel — status unmatched, held: demolished; removed from NRHP 2018 (removal sheet in NPS cache); footprint on site is successor/other building; no-model per SKILL.md
- 93001306 South Dakota Dept. of Transportation Bridge No. 49-095-190 — status unmatched, held: structure: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
