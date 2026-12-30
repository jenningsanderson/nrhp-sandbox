---
nrhp_ref: '80003304'
nrhp_refs_all:
- '80003304'
name: Damascus School
state: oregon
county: Clackamas
county_slug: clackamas
city: Damascus
address: 14711 SE Anderson Rd.
gers_id: cd3e85c4-8aff-44b4-bc51-02e0b9cb48a9
status: finished
publishable: true
held_reason: null
lon: -122.4588506111111
lat: 45.4159975
eave_height_m: 3.9
total_height_m: 10.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003304.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003304.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003304
  review: pipeline/manual-review/80003304-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: 'Footprint L 19.1x17.9m/265m2 vs text volumes ~150m2: shape/orientation match, scale
    ~1.3x linear. Publishable with mismatch labelled.'
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: **publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/80003304.py
model_file: models/oregon/clackamas/models-by-gers/cd3e85c4-8aff-44b4-bc51-02e0b9cb48a9.gltf
index: models/oregon/clackamas/index.yaml
anchor:
  lon: -122.4588506111111
  lat: 45.4159975
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000900000089a6fd205c9d5ec02c3fba2242b546409f07d220609d5ec085e6dfd341b5464093b8d8fe5f9d5ec0daf0aabd3eb54640cf04d4e55e9d5ec0e6289bcd3eb54640c4b5dac35e9d5ec052e5c5d33cb546400c6b74185d9d5ec05e1db6e33cb546404d5a023a5d9d5ec0c280ca9d3eb546409582c9e85b9d5ec0ceb8baad3eb5464089a6fd205c9d5ec02c3fba2242b54640
  bbox:
  - -122.4589922
  - 45.4159188
  - -122.4587347
  - 45.4160808
  index_anchor_offset_m: 3.26
---

# 80003304 — Damascus School

14711 SE Anderson Rd., Damascus, Clackamas County, Oregon.

Status **finished**. GERS `cd3e85c4-8aff-44b4-bc51-02e0b9cb48a9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003304.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint L 19.1x17.9m/265m2 vs text volumes ~150m2: shape/orientation match, scale ~1.3x linear. Publishable with mismatch labelled.

## Gaps

- Footprint oversize vs text dims (see mismatch); volumes scaled to footprint envelope; porch aedicula superseded by vestibule per text

## Judge / review summary

Review verdicts: Verdict: **publishable independentReview: recorded (separate agent)
