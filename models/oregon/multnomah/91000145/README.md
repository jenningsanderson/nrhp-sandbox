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
anchor:
  lon: -122.62592914444446
  lat: 45.52285523333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/oregon-multnomah/phase1.json
  footprint_wkb_hex: 01030000000100000009000000a5f386a00fa85ec0f353c14debc2464099e9a8b40fa85ec0e1a018b4ebc24640955286600ba85ec0f80ac160edc2464059654bfb0ba85ec02683ed71f0c24640b644d37e10a85ec044a2d0b2eec24640b0e3bf4010a85ec0d4be1479edc24640c24b153111a85ec04badf71bedc246404544d6bf10a85ec0a0cb2fdeeac24640a5f386a00fa85ec0f353c14debc24640
  bbox:
  - -122.6260493
  - 45.5227926
  - -122.6256944
  - 45.5229628
  index_anchor_offset_m: 5.34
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
