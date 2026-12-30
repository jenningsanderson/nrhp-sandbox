---
nrhp_ref: '14001159'
nrhp_refs_all:
- '14001159'
name: Look-Out on Cape Foulweather, The
state: oregon
county: Lincoln
county_slug: lincoln
city: Otter Rock
address: 4905 Otter Crest Loop
gers_id: 98b90bdf-6dff-424c-bd1f-290b08f0bc2c
status: finished
publishable: true
held_reason: null
lon: -124.06667868571428
lat: 44.760501257142856
eave_height_m: 4.6
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14001159.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14001159.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14001159
  review: pipeline/manual-review/14001159-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/14001159.py
model_file: models/oregon/lincoln/models-by-gers/98b90bdf-6dff-424c-bd1f-290b08f0bc2c.gltf
index: models/oregon/lincoln/index.yaml
anchor:
  lon: -124.06667868571428
  lat: 44.760501257142856
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000070000006c9ed96443045fc0a325ea60586146405afc016a45045fc06c34ca445b6146407d2b6dcc46045fc07fedaa515961464066ad574744045fc063fa14b6556146401913acbb43045fc003d8367b566146404233993b44045fc056bcec32576146406c9ed96443045fc0a325ea6058614640
  bbox:
  - -124.0668212
  - 44.7604282
  - -124.0666134
  - 44.7605978
  index_anchor_offset_m: 3.95
---

# 14001159 — Look-Out on Cape Foulweather, The

4905 Otter Crest Loop, Otter Rock, Lincoln County, Oregon.

Status **finished**. GERS `98b90bdf-6dff-424c-bd1f-290b08f0bc2c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/14001159.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)
