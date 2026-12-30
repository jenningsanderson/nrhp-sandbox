---
nrhp_ref: '79001419'
nrhp_refs_all:
- '79001419'
name: Trowbridge Dairy
state: montana
county: Park
county_slug: park
city: Livingston
address: 207 S. M St.
gers_id: 70df7e7f-5b1a-4262-a4de-dcb1feaae771
status: finished
publishable: true
held_reason: null
lon: -110.5459204
lat: 45.6670634
eave_height_m: 2.63
total_height_m: 6.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001419.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001419.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001419
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: Rectangle 16.2x9.1m lacks the three sections' offsets/stepping visible in photo;
    sections modeled aligned to SE wall with north walls stepping in, within footprint envelope. Barns/shed
    outside footprint not modeled.
  gaps_count: 6
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/79001419.py
model_file: models/montana/park/models-by-gers/70df7e7f-5b1a-4262-a4de-dcb1feaae771.gltf
index: models/montana/park/index.yaml
anchor:
  lon: -110.5459204
  lat: 45.6670634
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000efc517edf1a25bc08044132862d546402b1213d4f0a25bc02861a6ed5fd546402d7aa702eea25bc0158e209562d54640f12dac1befa25bc03eedf0d764d54640efc517edf1a25bc08044132862d54640
  bbox:
  - -110.546016
  - 45.66699
  - -110.545777
  - 45.66714
  index_anchor_offset_m: 1.86
---

# 79001419 — Trowbridge Dairy

207 S. M St., Livingston, Park County, Montana.

Status **finished**. GERS `70df7e7f-5b1a-4262-a4de-dcb1feaae771`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79001419.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- house on the west, facing South M Street, is a 1-story, wood frame building, consisting of three rectangular, gable-roofed sections, which diminish in size and height toward the back
- All are sided with white clapboard, with boxed corners
- stained glass panel over the front window which is sheltered by a centered shed porch, supported by four turned posts
- two, small 2-story barns and a long, low shed
- southern-most barn has two dormers

## Footprint mismatch

Rectangle 16.2x9.1m lacks the three sections' offsets/stepping visible in photo; sections modeled aligned to SE wall with north walls stepping in, within footprint envelope. Barns/shed outside footprint not modeled.

## Gaps

- Barns and shed east of house (Photos p.3) are contributing structures but outside matched footprint - not modeled, flagged
- Footprint is a plain rectangle with no section offsets; diminishing section widths/porch recess are interpretation of text+photo
- Front (SW) facade door/window arrangement inferred - photo p.1 is side elevation looking south, front not photographed
- Porch placed in north recess as photographed; text calls it centered shed porch over front window - exact plan ambiguous
- Heights by photo proportion; Overture 2.63m/total 4.82m rejected as too low for photographed ridge/chimneys
- Stained glass rendered as dark accent panel, colours unknown

## Judge / review summary

_No judge/review summary recorded in index.yaml._
