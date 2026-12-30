---
nrhp_ref: 04001068
nrhp_refs_all:
- 04001068
name: Archibald, Steven and Elizabeth, Farmstead
state: oregon
county: Linn
county_slug: linn
city: Tangent
address: 31888 Wirth Rd.
gers_id: 6bc5f11a-463b-479b-b187-2285142a7121
status: finished
publishable: true
held_reason: null
lon: -123.08010879999999
lat: 44.51223304
eave_height_m: 6.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04001068.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04001068.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04001068
  review: pipeline/manual-review/04001068-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/04001068.py
model_file: models/oregon/linn/models-by-gers/6bc5f11a-463b-479b-b187-2285142a7121.gltf
index: models/oregon/linn/index.yaml
anchor:
  lon: -123.08010879999999
  lat: 44.51223304
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000725de79521c55ec06363b9008f414640d82ec8f11ec55ec0042d6eed8e414640383701e11ec55ec0ba545ba0934146400706b58421c55ec01a8ba6b393414640725de79521c55ec06363b9008f414640
  bbox:
  - -123.0801749
  - 44.5121743
  - -123.0800097
  - 44.51232
  index_anchor_offset_m: 2.03
---

# 04001068 — Archibald, Steven and Elizabeth, Farmstead

31888 Wirth Rd., Tangent, Linn County, Oregon.

Status **finished**. GERS `6bc5f11a-463b-479b-b187-2285142a7121`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/04001068.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)
