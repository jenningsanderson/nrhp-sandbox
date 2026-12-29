# Gallatin churn 2026-12-28 — Tier B unmatched targets
Targets: 82003164 Maudlow School, 87001828 Panton House, 81000346 Rea School,
87001838 Spieth Houses, 00001566 Methodist Episcopal Church (Three Forks).
Phase 1: per-target envelope = NRHP point expanded 1 km (county envelope spans
West Yellowstone–Maudlow, not fetched whole; recorded per entry in index).
Latest Overture discovered via stac.overturemaps.org/catalog.json at run start:
2026-12-16.0 (queue was 2026-11-18.0). Buildings/addresses/places range-read
from GeoParquet inside each 1 km envelope; raw near-candidates in phase1.json.
Candidate rejection/reassignment evidence per building in index.yaml metadata
and pipeline/manual-review/<ref>-REVIEW.md. All five matched-assumptive flagged;
Spieth = two GERS models (contributing=2). Census entries added to
models/montana/gallatin/index.yaml (68 -> 74 entries, 72 finished, 2 held).
Nomination PDFs cache-first sequential in cache/ (no 429). No site/Vite touched,
no push.
