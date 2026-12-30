---
nrhp_ref: '91000170'
nrhp_refs_all:
- '91000170'
name: Musick Guard Station
state: oregon
county: Lane
county_slug: lane
city: Cottage Grove
address: NE of Bohemia Mtn., Umpqua NF
gers_id: 4cccd30f-8fba-41c7-b54a-3b2638069d3e
status: finished
publishable: true
held_reason: null
lon: -122.64175678
lat: 43.58101558
eave_height_m: 3.4
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000170.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000170.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000170
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/91000170.py
model_file: models/oregon/lane/models-by-gers/4cccd30f-8fba-41c7-b54a-3b2638069d3e.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -122.64175678
  lat: 43.58101558
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000003da9407713a95ec08d6eced25fca4540e4011bc613a95ec0659934fc5dca4540f1cfb12811a95ec0718fa50f5dca45404b77d7d910a95ec09a643fe65eca45403da9407713a95ec08d6eced25fca4540
  bbox:
  - -122.6418319
  - 43.580965
  - -122.6416535
  - 43.5810493
  index_anchor_offset_m: 1.47
---

# 91000170 — Musick Guard Station

NE of Bohemia Mtn., Umpqua NF, Cottage Grove, Lane County, Oregon.

Status **finished**. GERS `4cccd30f-8fba-41c7-b54a-3b2638069d3e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000170.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000170 — Musick Guard Station, Cottage Grove**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 1st rustic guard station,semi-lunate shiplap suggesting log,split-shake high gable peeled-pole brackets,rubble chimney,shutters,W gable porch pole posts,photo W/S
Model: eave 3.4 m, total 6.8 m; GERS 4cccd30f-8fba-41c7-b54a-3b2638069d3e; Overture footprint area 85 m2, queue height None, floors None, match score 63.5. Bespoke script pipeline/manual/91000170.py (footprint-rooted, no generic generator, no photo textures).
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were render azimuth hiding principal facade/portico/tower, roof ridge conflated with tower/cupola total on landmark buildings, and landmark features too small/hidden. Render2 fixes: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, belfry/dome/gallery features raised/enlarged, window height increased on tall civic facades where noted in script.
Held: no
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/91000170.py; models/oregon/by-gers/4cccd30f-8fba-41c7-b54a-3b2638069d3e/model.gltf; models/oregon/by-gers/4cccd30f-8fba-41c7-b54a-3b2638069d3e/metadata.json; render1; render2; 91000170-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: W gable porch enlarged and high gable steepened (TOTAL 6.8->7.6) per W/S photo/Sec7. Regenerated bespoke script (no procedural generator), render3 saved: render3.
