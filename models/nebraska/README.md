# Nebraska — NRHP models (in progress)

Draft state branch. Census (NPS NRHP GIS, retrieved 2026-12-31): 1,072 refs
(786 buildings, 163 districts, 90 structures, 31 sites, 2 objects) across
87 counties with records. Overture release 2026-12-16.0 (latest via STAC).

County work proceeds smallest-first: county `index.yaml` census +
per-building `sculpt.py`/`README.md`, individually sculpted from nomination
text/photos, separately judged, shipped with honest quality. Model packages
are archived locally, not in git.

Wave 1 complete (26 smallest counties, ≤4 refs each): 65 census entries —
14 finished, 20 held, 31 unmatched (25 non-building records plus 6 building
records with no defensible footprint match; see county indexes for reasons).
34 sculpt scripts, each fix-round re-judged where initially held. Remaining:
61 counties with records, 1,007 refs, 746 building records.
