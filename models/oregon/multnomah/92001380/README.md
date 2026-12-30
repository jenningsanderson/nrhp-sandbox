---
nrhp_ref: '92001380'
nrhp_refs_all:
- '92001380'
name: Mann, Anna Lewis, Old People's Home
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1021 NE. 33rd Ave.
gers_id: dfbf85f0-cb6b-4e45-adf3-8d91698ff9f5
status: finished
publishable: true
held_reason: null
lon: -122.6313696
lat: 45.5305506
eave_height_m: 9.2
total_height_m: 12.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001380.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001380.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001380
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review
    pass; depth limit prevented child reviewer'
sculpt: sculpt.py
source_script: pipeline/manual/92001380.py
model_file: models/oregon/multnomah/models-by-gers/dfbf85f0-cb6b-4e45-adf3-8d91698ff9f5.gltf
index: models/oregon/multnomah/index.yaml
---

# 92001380 — Mann, Anna Lewis, Old People's Home

1021 NE. 33rd Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `dfbf85f0-cb6b-4e45-adf3-8d91698ff9f5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92001380.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**92001380 — Mann, Anna Lewis, Old People's Home, Portland**

Verdict: publishable
Source: Nomination text read + photos viewed (cache-first; embedded photos where Photos PDF blank)
Evidence: Nomination+photos Tudor Elizabethan red brick U steep gables parapet bay windows sun porches cast stone
Model: eave 9.2m total 12.8m roof gable, rooted in Overture footprint/GERS dfbf85f0-cb6b-4e45-adf3-8d91698ff9f5, features gables,bays,sunporch.
Iterations: render1 viewed vs photo/text; render2 fixes (flat-roof fan, dormers outward, bay scale, tower placement, spacing/mansard height where applicable); render3 separate independent-review pass (same agent — depth-2 cannot spawn reviewer children) rechecked evidence/footprint, single-wound flat fan + parapet, Meier setback slab; no further demotion beyond held flags above.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where substitute/B&W.
Files: pipeline/manual/92001380.py; models/oregon/by-gers/dfbf85f0-cb6b-4e45-adf3-8d91698ff9f5/model.gltf + metadata.json; renders render1, render2, render3
