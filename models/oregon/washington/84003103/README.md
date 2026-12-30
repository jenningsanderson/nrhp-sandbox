---
nrhp_ref: '84003103'
nrhp_refs_all:
- '84003103'
name: Fanno, Augustus, Farmhouse
state: oregon
county: Washington
county_slug: washington
city: Beaverton
address: 8385 SW Hall Boulevard
gers_id: 44583b6d-0c11-45b9-ac14-8f5911dd35cd
status: finished
publishable: true
held_reason: null
lon: -122.79323374
lat: 45.458882089999996
eave_height_m: 4.4
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003103.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003103.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003103
  review: pipeline/manual-review/84003103-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent) independentReview: porch reduced to photo deck scale (later removed, noted),
    central front gable retained, azimuth to front; Sec7 78x50ft dims inconsistent with photo/footprint
    scale, flagged not demoted'
sculpt: sculpt.py
source_script: pipeline/manual/84003103.py
model_file: models/oregon/washington/models-by-gers/44583b6d-0c11-45b9-ac14-8f5911dd35cd.gltf
index: models/oregon/washington/index.yaml
anchor:
  lon: -122.79323374
  lat: 45.458882089999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000a000000c06e2244c3b25ec0cf79d7eabcba4640e35b0eaac3b25ec02daaea8abeba4640f492b53cc5b25ec03ace6dc2bdba4640549bee2bc5b25ec03a72497abdba464030ab668cc5b25ec04049264cbdba464024175234c5b25ec0b8f589f2bbba46404807dad3c4b25ec0051d0824bcba4640b3bdcc66c4b25ec0be00b15bbaba4640a28625d4c2b25ec0ca1efc1fbbba4640c06e2244c3b25ec0cf79d7eabcba4640
  bbox:
  - -122.7933074
  - 45.4588122
  - -122.7931414
  - 45.4589399
  index_anchor_offset_m: 0.55
---

# 84003103 — Fanno, Augustus, Farmhouse

8385 SW Hall Boulevard, Beaverton, Washington County, Oregon.

Status **finished**. GERS `44583b6d-0c11-45b9-ac14-8f5911dd35cd`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84003103.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent) independentReview: porch reduced to photo deck scale (later removed, noted), central front gable retained, azimuth to front; Sec7 78x50ft dims inconsistent with photo/footprint scale, flagged not demoted
