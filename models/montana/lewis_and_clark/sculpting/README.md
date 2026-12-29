# Lewis & Clark sculpting rebuild (2026-12-29)

All 55 records rebuilt from scratch. Each `<NRHP_ID>/` contains bespoke
`sculpt.py` (stages 1 massing, 2 openings/features, 3 refinement, 4 judge
fix, 5 fix-loop where applicable), `iteration-*.png` renders per round,
`README.md` (evidence, materials, anchor, improvement per round, gaps),
`JUDGE.md` (independent blind judge, rubric scores, verdict), candidate glTF.

Pass bar: footprintFit >=3, no category <3, mean >=3.5.
Result: **29 publishable, 26 held** (old index: 49 finished / 6 held).
Only judge-passed candidates were promoted to `models-by-gers/`; held entries
are machine-readable in county `index.yaml` with review agent IDs.
Parquet publish is on-demand; no web manifest.
