---
nrhp_ref: '13000119'
nrhp_refs_all:
- '13000119'
name: Bennes, John Virginius and Annice, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 122 SW. Marconi Ave.
gers_id: 1bbe25e3-e036-473e-a8d9-a2067fe0ccc0
status: finished
publishable: true
held_reason: null
lon: -122.70500045
lat: 45.522948875
eave_height_m: 6.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000119.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000119.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000119
  review: pipeline/manual-review/13000119-REVIEW.md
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
source_script: pipeline/manual/13000119.py
model_file: models/oregon/multnomah/models-by-gers/1bbe25e3-e036-473e-a8d9-a2067fe0ccc0.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.70500045
  lat: 45.522948875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000008000000922c16751cad5ec0684aa1e2eec246402d08e57d1cad5ec02507ec6af2c24640250bf37920ad5ec0722e6a9cf2c246407e25468520ad5ec050c01b77efc24640135be61920ad5ec0387e4d7befc24640eadb381820ad5ec02cea3823efc24640af0b3f381fad5ec06878b306efc24640922c16751cad5ec0684aa1e2eec24640
  bbox:
  - -122.7051099
  - 45.5229152
  - -122.7048619
  - 45.5230289
  index_anchor_offset_m: 3.43
---

# 13000119 — Bennes, John Virginius and Annice, House

122 SW. Marconi Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `1bbe25e3-e036-473e-a8d9-a2067fe0ccc0`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/13000119.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)
