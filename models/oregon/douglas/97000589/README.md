---
nrhp_ref: '97000589'
nrhp_refs_all:
- '97000589'
name: Kohlhagen Building
state: oregon
county: Douglas
county_slug: douglas
city: Roseburg
address: 630 SE. Jackson St.
gers_id: 9cc16d1f-b7e5-4d82-883a-9d56570e7b66
status: held
publishable: false
held_reason: HELD footprint 499m2 truncated vs 80x90ft 669m2
lon: -123.3446697
lat: 43.2085472
eave_height_m: 7.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000589.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000589.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000589
quality:
  verdict: held
  held_reason: HELD footprint 499m2 truncated vs 80x90ft 669m2
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: HELD footprint 499m2 truncated vs 80x90ft 669m2
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: HELD — HELD footprint 499m2 truncated vs 80x90ft 669m2'
sculpt: sculpt.py
source_script: pipeline/manual/97000589.py
model_file: models/oregon/douglas/models-by-gers/9cc16d1f-b7e5-4d82-883a-9d56570e7b66.gltf
index: models/oregon/douglas/index.yaml
---

# 97000589 — Kohlhagen Building

630 SE. Jackson St., Roseburg, Douglas County, Oregon.

Status **held** — held: HELD footprint 499m2 truncated vs 80x90ft 669m2. GERS `9cc16d1f-b7e5-4d82-883a-9d56570e7b66`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000589.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

HELD footprint 499m2 truncated vs 80x90ft 669m2

## Gaps

- HELD footprint 499m2 truncated vs 80x90ft 669m2
- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: HELD — HELD footprint 499m2 truncated vs 80x90ft 669m2

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**97000589 — Kohlhagen Building, Roseburg**

Verdict: HELD — HELD footprint 499m2 truncated vs 80x90ft 669m2
Source: Nomination text read + photos viewed (cache-first; embedded photos where Photos PDF blank)
Evidence: Nomination+photos 2st brick Commercial Italianate 3 storefronts tin frieze cornice 80x90ft
Model: eave 7.6m total 8.6m roof flat, rooted in Overture footprint/GERS 9cc16d1f-b7e5-4d82-883a-9d56570e7b66, features storefront,cornice,frieze.
Iterations: render1 viewed vs photo/text; render2 fixes (flat-roof fan, dormers outward, bay scale, tower placement, spacing/mansard height where applicable); render3 separate independent-review pass (same agent — depth-2 cannot spawn reviewer children) rechecked evidence/footprint, single-wound flat fan + parapet, Meier setback slab; no further demotion beyond held flags above.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where substitute/B&W.
Files: pipeline/manual/97000589.py; models/oregon/by-gers/9cc16d1f-b7e5-4d82-883a-9d56570e7b66/model.gltf + metadata.json; renders render1, render2, render3
