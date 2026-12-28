# Carbon churn 2026-12-28 — unmatched Tier A/B not in index (3, all Tier B)
Targets: 87001246 Wool Warehouse (Bridger), 89000155 Lockhart, Caroline, Ranch
(Dead Hill), 92001780 Benson, Dr. Theodore J., House (Fromberg).
Phase 1: per-target envelope = NRHP point expanded 1 km (targets span
Bridger/Fromberg/Dead Hill; whole-county envelope not fetched; recorded per
entry in index). Latest Overture discovered via stac.overturemaps.org/catalog.json
at run start: 2026-12-16.0 (queue was 2026-11-18.0). Buildings/addresses/places
range-read from GeoParquet inside each 1 km envelope; raw candidates phase1.json.
Candidate rejection/reassignment evidence per building in index.yaml metadata
and pipeline/manual-review/<ref>-REVIEW.md.
- Wool Warehouse HELD unmatched: demolished per Carbon County Preservation
  Plan updated 2022; nearest footprint is Bridger Town Hall/Police
  (314 E Broadway/108 S D St), not forced. No model file.
- Lockhart Ranch FINISHED main house only (14 contributing): reassigned
  fb772406 (contains 246 Deadman Creek Rd); nearest cabin-scale rejected.
- Benson House FINISHED (barn separate footprint not modeled): 8c87cf36
  contains 12 Montana Ave N vs listed 10 N Montana, assumptive flagged.
Census entries added to models/montana/carbon/index.yaml (41 -> 44 entries,
42 finished, 2 held, 0 queued, 42 publishableRefs).
Nomination PDFs cache-first sequential in cache/ (no 429). Bespoke scripts
pipeline/manual/<ref>.py, renders 1-3 + REVIEW.md in pipeline/manual-review/.
Reviewer = same-agent critical judge (depth 2/2, NOT independent).
No site/manifest/other county touched, no push.
