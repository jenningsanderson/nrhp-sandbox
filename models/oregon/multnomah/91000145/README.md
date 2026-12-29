---
nrhp_ref: '91000145'
nrhp_refs_all:
- '91000145'
name: Murphy, Paul C., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 3574 E. Burnside St.
gers_id: c2fd9152-cf11-4766-8f1b-d6e4cf2ba3c7
status: finished
publishable: true
held_reason: null
lon: -122.62587165302318
lat: 45.5228815126528
eave_height_m: 6.8
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000145.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000145.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000145
  review: pipeline/manual-review/91000145-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: assumptive-delineated-lobe
  provisional: true
  footprint_mismatch: merged-oversize-delineated-lobe
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: HELD — Footprint 279m2/28x19m oversize vs 50x26ft house (121m2);
    merges garage/terraces/extra mass, modelled on footprint, needs rematch | Verdict: Held for rematch
    after independent review. independentReviewNote: same-agent critical judge render1-3 (depth 2/2, cannot
    spawn separate reviewer); NOT independent review'
sculpt: sculpt.py
source_script: pipeline/manual/91000145.py
model_file: models/oregon/multnomah/models-by-gers/c2fd9152-cf11-4766-8f1b-d6e4cf2ba3c7.gltf
index: models/oregon/multnomah/index.yaml
---

# 91000145 — Murphy, Paul C., House

3574 E. Burnside St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `c2fd9152-cf11-4766-8f1b-d6e4cf2ba3c7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000145.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

merged-oversize-delineated-lobe

## Gaps

- Polygon 279m2 vs 121m2 house: central lobe delineated along long axis, terrace/garage extra excluded
- Jerkinhead/multi-gable simplified

## Judge / review summary

Review verdicts: Verdict: HELD — Footprint 279m2/28x19m oversize vs 50x26ft house (121m2); merges garage/terraces/extra mass, modelled on footprint, needs rematch | Verdict: Held for rematch after independent review. independentReviewNote: same-agent critical judge render1-3 (depth 2/2, cannot spawn separate reviewer); NOT independent review
