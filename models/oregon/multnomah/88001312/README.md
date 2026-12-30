---
nrhp_ref: '88001312'
nrhp_refs_all:
- '88001312'
name: Young, John Eben, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 916 S.W. King St.
gers_id: 4d44339d-72c1-456f-9e03-01c4980e1864
status: finished
publishable: true
held_reason: null
lon: -122.69514158
lat: 45.52172486
eave_height_m: 7.0
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001312.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001312.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001312
  review: pipeline/manual-review/88001312-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: assumptive-delineated-lobe
  provisional: true
  footprint_mismatch: merged-oversize-delineated-lobe
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Held for
    rematch after independent review. independentReviewNote: same-agent critical judge render1-3 (depth
    2/2, cannot spawn separate reviewer); NOT independent review'
sculpt: sculpt.py
source_script: pipeline/manual/88001312.py
model_file: models/oregon/multnomah/models-by-gers/4d44339d-72c1-456f-9e03-01c4980e1864.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69514158
  lat: 45.52172486
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-multnomah/phase1.json
  footprint_wkb_hex: 01030000000100000005000000bbbe6ac07bac5ec0a06010a2c6c24640af9d83c27bac5ec0455156c2c9c24640a1116c5c7fac5ec00490dac4c9c24640f40fc75f7fac5ec0fa635a9bc6c24640bbbe6ac07bac5ec0a06010a2c6c24640
  bbox:
  - -122.6952743
  - 45.521686
  - -122.6950532
  - 45.5217825
  index_anchor_offset_m: 2.03
---

# 88001312 — Young, John Eben, House

916 S.W. King St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `4d44339d-72c1-456f-9e03-01c4980e1864`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88001312.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

merged-oversize-delineated-lobe

## Gaps

- East 5m of rectangle is rear deck/extra mass, modelled low not as house
- Gambrel dormer simplified

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Held for rematch after independent review. independentReviewNote: same-agent critical judge render1-3 (depth 2/2, cannot spawn separate reviewer); NOT independent review
