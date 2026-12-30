---
nrhp_ref: 01001391
nrhp_refs_all:
- 01001391
name: Blackaby, James Rowley and Mary J., House
state: oregon
county: Malheur
county_slug: malheur
city: Ontario
address: 717 SW 2nd St.
gers_id: 8f69918c-aca9-4b1a-9fae-65c50963c6f6
status: finished
publishable: true
held_reason: null
lon: -116.96784491999999
lat: 44.02070118
eave_height_m: 7.0
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01001391.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01001391.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01001391
  review: pipeline/manual-review/01001391-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/01001391.py
model_file: models/oregon/malheur/models-by-gers/8f69918c-aca9-4b1a-9fae-65c50963c6f6.gltf
index: models/oregon/malheur/index.yaml
anchor:
  lon: -116.96784491999999
  lat: 44.02070118
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000500000026e2adf3ef3d5dc02294522ba70246403c77cc8af23d5dc0f7281202a8024640d7dcd1fff23d5dc0f35da516a50246408ba71e69f03d5dc088090f3fa402464026e2adf3ef3d5dc02294522ba7024640
  bbox:
  - -116.9679565
  - 44.0206374
  - -116.9677705
  - 44.0207522
  index_anchor_offset_m: 1.65
---

# 01001391 — Blackaby, James Rowley and Mary J., House

717 SW 2nd St., Ontario, Malheur County, Oregon.

Status **finished**. GERS `8f69918c-aca9-4b1a-9fae-65c50963c6f6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/01001391.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
