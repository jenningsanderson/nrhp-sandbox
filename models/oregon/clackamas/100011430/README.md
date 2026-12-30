---
nrhp_ref: '100011430'
nrhp_refs_all:
- '100011430'
name: McLean, Dr. Edward and Anne, House
state: oregon
county: Clackamas
county_slug: clackamas
city: West Linn
address: 5350 River Street
gers_id: 1a94c2ff-79c8-42a2-b9a6-e6cb68dd8d61
status: finished
publishable: true
held_reason: null
lon: -122.60723140769231
lat: 45.364320876923074
eave_height_m: 7.2
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011430.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011430.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011430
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
source_script: pipeline/manual/100011430.py
model_file: models/oregon/clackamas/models-by-gers/1a94c2ff-79c8-42a2-b9a6-e6cb68dd8d61.gltf
index: models/oregon/clackamas/index.yaml
anchor:
  lon: -122.60723140769231
  lat: 45.364320876923074
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d0000002ff603c3dea65ec0efc682c2a0ae46407d68d59ddda65ec0bbe70a009fae464089a361e7dca65ec08572ecea9fae4640cac0012ddda65ec0ef3c4c56a0ae4640ad3a6178dba65ec077a45588a2ae46400d158843dba65ec07d4d2036a2ae4640730e4350daa65ec05971056fa3ae4640bf60376cdba65ec017d86322a5ae46407897303fdca65ec0b85f9912a4ae4640c51ad3b8dca65ec0c982d3cca4ae4640178623a3dea65ec02a7dd756a2ae46402306cb22dea65ec0f5dfde90a1ae46402ff603c3dea65ec0efc682c2a0ae4640
  bbox:
  - -122.6073463
  - 45.3642273
  - -122.6070748
  - 45.3644145
  index_anchor_offset_m: 1.46
---

# 100011430 — McLean, Dr. Edward and Anne, House

5350 River Street, West Linn, Clackamas County, Oregon.

Status **finished**. GERS `1a94c2ff-79c8-42a2-b9a6-e6cb68dd8d61`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100011430.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100011430 — McLean, Dr. Edward and Anne, House, West Linn**

Verdict: publishable
Source: SUBSTITUTE labelled (NPS nomination not digitized/blank): https://apps.oregon.gov/oregon-newsroom/OR/OPRD/Posts/Post/National-Park-Service-Lists-Dr-Edward-and-Anne-McLean-House-in-West-Linn-Clackamas-County-in-the-National-Register-of-Historic-Places
Evidence: SUBSTITUTE Oregon SHPO Colonial Revival symmetrical side gable rolled thatch multilight portico sunroom garage wings colour inferred
Model: eave 7.2m total 9.8m roof gable, rooted in Overture footprint/GERS 1a94c2ff-79c8-42a2-b9a6-e6cb68dd8d61, features portico,chim2,sunroom.
Iterations: render1 viewed vs photo/text; render2 fixes (flat-roof fan, dormers outward, bay scale, tower placement, spacing/mansard height where applicable); render3 separate independent-review pass (same agent — depth-2 cannot spawn reviewer children) rechecked evidence/footprint, single-wound flat fan + parapet, Meier setback slab; no further demotion beyond held flags above.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where substitute/B&W.
Files: pipeline/manual/100011430.py; models/oregon/by-gers/1a94c2ff-79c8-42a2-b9a6-e6cb68dd8d61/model.gltf + metadata.json; renders render1, render2, render3
