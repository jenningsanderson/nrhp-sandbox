---
nrhp_ref: '15000615'
nrhp_refs_all:
- '15000615'
name: Masters, Andrew Jackson and Sarah Jane, House
state: oregon
county: Washington
county_slug: washington
city: Aloha
address: 20650 SW. Kinnaman Rd.
gers_id: 69ddcec4-e3ff-4f95-957f-51200e96a562
status: finished
publishable: true
held_reason: null
lon: -122.8896761111111
lat: 45.48881146666667
eave_height_m: 6.2
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000615.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000615.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000615
  review: pipeline/manual-review/15000615-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/15000615.py
model_file: models/oregon/washington/models-by-gers/69ddcec4-e3ff-4f95-957f-51200e96a562.gltf
index: models/oregon/washington/index.yaml
anchor:
  lon: -122.8896761111111
  lat: 45.48881146666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000090000004415fe0cefb85ec0fc5d8e0d93be46409c6b98a1f1b85ec085e574fe92be464073ecea9ff1b85ec08b602d8892be46405bd82ec8f1b85ec0f7a0568792be4640375e70bcf1b85ec06a0c84ae8ebe464067d13b15f0b85ec0cf47beb78ebe4640e44e441af0b85ec0e6b1666490be46403ef90505efb85ec0f8ee456a90be46404415fe0cefb85ec0fc5d8e0d93be4640
  bbox:
  - -122.8897572
  - 45.4887293
  - -122.8895886
  - 45.4888627
  index_anchor_offset_m: 0.42
---

# 15000615 — Masters, Andrew Jackson and Sarah Jane, House

20650 SW. Kinnaman Rd., Aloha, Washington County, Oregon.

Status **finished**. GERS `69ddcec4-e3ff-4f95-957f-51200e96a562`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/15000615.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
