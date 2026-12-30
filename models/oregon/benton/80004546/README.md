---
nrhp_ref: '80004546'
nrhp_refs_all:
- '80004546'
name: Wilson, James O., House
state: oregon
county: Benton
county_slug: benton
city: Corvallis
address: 340 SW 5th St.
gers_id: 8cf4aaa6-0128-4a5a-b2da-144bfaff721f
status: finished
publishable: true
held_reason: null
lon: -123.26478262352941
lat: 44.56227107647059
eave_height_m: 6.7
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004546.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004546.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004546
  review: pipeline/manual-review/80004546-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/80004546.py
model_file: models/oregon/benton/models-by-gers/8cf4aaa6-0128-4a5a-b2da-144bfaff721f.gltf
index: models/oregon/benton/index.yaml
anchor:
  lon: -123.26478262352941
  lat: 44.56227107647059
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000110000008368ad68f3d05ec075779d0df9474640cb000638f3d05ec0c242f7f6f8474640d1782288f3d05ec04c2c3aa3f7474640f53a9803f3d05ec01c4c7963f7474640d1eeeb1bf3d05ec0993f4bfcf6474640728d2a1ef2d05ec0e17b7f83f6474640b4379d09f2d05ec05850bddaf647464008af5ddaf0d05ec0c3d89d49f6474640a9d7d248f0d05ec016e52db2f8474640613f7a79f0d05ec05dd9aac9f8474640d8898164f0d05ec092ec6c23f9474640eaf1d654f1d05ec039735996f94746406d8bd761f1d05ec0454f255ef9474640135443d1f2d05ec05c774e0efa47464090d14bd6f2d05ec068812cfaf9474640f568aa27f3d05ec027eec220fa4746408368ad68f3d05ec075779d0df9474640
  bbox:
  - -123.264864
  - 44.5622036
  - -123.2646658
  - 44.5623208
  index_anchor_offset_m: 1.79
---

# 80004546 — Wilson, James O., House

340 SW 5th St., Corvallis, Benton County, Oregon.

Status **finished**. GERS `8cf4aaa6-0128-4a5a-b2da-144bfaff721f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80004546.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
