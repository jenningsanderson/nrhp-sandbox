---
nrhp_ref: '07001505'
nrhp_refs_all:
- '07001505'
name: Shipley--Cook Farmstead
state: oregon
county: Clackamas
county_slug: clackamas
city: Lake Oswego
address: 18451 SW. Stafford Rd.
gers_id: b09fbef6-3be5-416c-aa1d-527612f39998
status: finished
publishable: true
held_reason: null
lon: -122.69147882857143
lat: 45.391679442857146
eave_height_m: 4.4
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07001505.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07001505.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07001505
  review: pipeline/manual-review/07001505-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/07001505.py
model_file: models/oregon/clackamas/models-by-gers/b09fbef6-3be5-416c-aa1d-527612f39998.gltf
index: models/oregon/clackamas/index.yaml
anchor:
  lon: -122.69147882857143
  lat: 45.391679442857146
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000015000000607df26643ac5ec0cae1934e24b24640d8f50b7643ac5ec0896e073422b24640d9710d7d41ac5ec0833b061a22b24640c12f3f8141ac5ec01e48838021b246401a78a4b041ac5ec07246de8321b2464026b094c041ac5ec049e70d411fb246409ee9ca0c40ac5ec06d33ba281fb246403eca880b40ac5ec02ca0504f1fb246403f9f12213fac5ec0082692431fb246406907b7103fac5ec05a6034d021b246400fbcb5a73fac5ec0951cc1d721b2464074e0e69e3fac5ec0dc80cf0f23b246407a6f0c0140ac5ec0307f2a1323b24640c7516ffc3fac5ec0dc3818a023b246400353173a40ac5ec02f3773a323b246401b95e53540ac5ec09a2fe53224b246404381881e42ac5ec076e3384b24b24640d224671742ac5ec0cf56146525b24640254e380543ac5ec05e11fc6f25b24640cc4aee0b43ac5ec04d648b4924b24640607df26643ac5ec0cae1934e24b24640
  bbox:
  - -122.6916175
  - 45.3915759
  - -122.6913492
  - 45.3917675
  index_anchor_offset_m: 1.7
---

# 07001505 — Shipley--Cook Farmstead

18451 SW. Stafford Rd., Lake Oswego, Clackamas County, Oregon.

Status **finished**. GERS `b09fbef6-3be5-416c-aa1d-527612f39998`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/07001505.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
