# Flathead churn 2026-12-28 — Tier B unmatched targets
Targets (4, all Tier B, unmatched in montana-review-queue.json, not in index):
84002465 Bull Head Lodge and Studio, 88001093 Schoenberger Homestead,
85003235 Izaak Walton Inn, 94000877 Continental Oil Filling Station.
Phase 1: per-target envelope = NRHP point +1 km (targets span Kalispell–
Essex–Big Prairie ~70 km; overall 4-point envelope+1km recorded in
phase1.json/index, not fetched whole — Gallatin precedent). Latest Overture
discovered via stac.overturemaps.org at run start: 2026-12-16.0.
Buildings/addresses/places range-read from GeoParquet in each envelope.
Candidate rejection/reassignment per building in index.yaml metadata and
pipeline/manual-review/<ref>-REVIEW.md. Census entries added to
models/montana/flathead/index.yaml (95 -> 99 entries, 97 finished, 2 held,
publishableRefs 99). Nomination PDFs cache-first sequential in cache/
(no 429), text read + photo pages viewed. Bespoke scripts pipeline/manual/
<ref>.py, renders x3 incl same-agent critical judge (depth limit, NOT
independent). Schoenberger sculpted at true 19x27ft but HELD: footprint
128.2m2 vs 47.7m2 core, footprint-fit 2/5. No site/manifest/other
counties touched, no push (coordinator).
