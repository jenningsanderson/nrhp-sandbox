---
nrhp_ref: '90000287'
nrhp_refs_all:
- '90000287'
name: Stettler, Frank C., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2606 NW. Lovejoy St.
gers_id: 57775086-3672-4f79-8b9a-f2be72b4cd0c
status: finished
publishable: true
held_reason: null
lon: -122.70456664736842
lat: 45.5294351368421
eave_height_m: 6.8
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000287.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000287.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000287
  review: pipeline/manual-review/90000287-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: assumptive-delineated-lobe
  provisional: true
  footprint_mismatch: merged-oversize-delineated-lobe
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: held (pending separate reviewer) | Verdict: Held after independent
    review (footprint mismatch retained; needs rematch). independentReviewNote: same-agent critical judge
    render1-3 (depth 2/2, cannot spawn separate reviewer); NOT independent review'
sculpt: sculpt.py
source_script: pipeline/manual/90000287.py
model_file: models/oregon/multnomah/models-by-gers/57775086-3672-4f79-8b9a-f2be72b4cd0c.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.70456664736842
  lat: 45.5294351368421
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-multnomah/phase1.json
  footprint_wkb_hex: 01030000000100000013000000fb230c0316ad5ec0f6fa496bc2c34640481d781016ad5ec04e68ed11c5c34640603134e815ad5ec006a2821ec5c34640cb8866f915ad5ec0f4ba8fedc6c3464018c4510317ad5ec0acf424fac6c3464077e3930417ad5ec0e70cd649c7c34640d0566f1e18ad5ec0e70cd649c7c34640dc77561c18ad5ec08e7f55e4c6c34640a6eb2ef518ad5ec09a8933d0c6c3464094ae4fef18ad5ec06b67f393c5c34640a6ba809719ad5ec012369776c5c34640c91d369119ad5ec054596f2fc4c3464005227a0819ad5ec0d1d67734c4c346404199ebd918ad5ec01a057756c1c3464071adf6b017ad5ec0cd391d6dc1c34640fa4be6b317ad5ec0d2246717c2c346402a183a1b17ad5ec0e461461dc2c346405397e71c17ad5ec01a750877c2c34640fb230c0316ad5ec0f6fa496bc2c34640
  bbox:
  - -122.704687
  - 45.5293377
  - -122.7044621
  - 45.5295193
  index_anchor_offset_m: 0.09
---

# 90000287 — Stettler, Frank C., House

2606 NW. Lovejoy St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `57775086-3672-4f79-8b9a-f2be72b4cd0c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000287.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

merged-oversize-delineated-lobe

## Gaps

- Main square lobe + south porte-cochere lobe in shared polygon
- Parallel gables simplified

## Judge / review summary

Review verdicts: Verdict: held (pending separate reviewer) | Verdict: Held after independent review (footprint mismatch retained; needs rematch). independentReviewNote: same-agent critical judge render1-3 (depth 2/2, cannot spawn separate reviewer); NOT independent review
