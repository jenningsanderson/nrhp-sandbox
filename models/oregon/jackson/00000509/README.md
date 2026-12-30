---
nrhp_ref: 00000509
nrhp_refs_all:
- 00000509
name: Dutchman Peak Lookout
state: oregon
county: Jackson
county_slug: jackson
city: Ashland
address: FS Rd. 20 approx. 25 mi. SW of Ashland
gers_id: 068bfe4b-9600-4c9c-aa54-fb6bcd2783c3
status: finished
publishable: true
held_reason: null
lon: -122.8908629
lat: 42.043595100000005
eave_height_m: 3.2
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000509.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000509.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000509
  review: pipeline/manual-review/00000509-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable'
sculpt: sculpt.py
source_script: pipeline/manual/00000509.py
model_file: models/oregon/jackson/models-by-gers/068bfe4b-9600-4c9c-aa54-fb6bcd2783c3.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.8908629
  lat: 42.043595100000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000007bf8325104b95ec0c0531223950545405179854f04b95ec0ead8f797930545406f7ec34403b95ec0a9177c9a9305454099fd704603b95ec013526d26950545407bf8325104b95ec0c053122395054540
  bbox:
  - -122.8908885
  - 42.0435667
  - -122.8908245
  - 42.0436142
  index_anchor_offset_m: 0.74
---

# 00000509 — Dutchman Peak Lookout

FS Rd. 20 approx. 25 mi. SW of Ashland, Ashland, Jackson County, Oregon.

Status **finished**. GERS `068bfe4b-9600-4c9c-aa54-fb6bcd2783c3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/00000509.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable
