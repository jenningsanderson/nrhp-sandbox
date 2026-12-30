---
nrhp_ref: '91000729'
nrhp_refs_all:
- '91000729'
name: Buck, Fred, House
state: montana
county: Ravalli
county_slug: ravalli
city: Stevensville
address: 217 Buck St.
gers_id: 48906af7-2806-4faf-adc3-8aadc5ed3e79
status: finished
publishable: true
held_reason: null
lon: -114.09503222857143
lat: 46.51045727142857
eave_height_m: 4.51
total_height_m: 8.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000729.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000729.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000729
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: 'Minor: footprint used as-is in rotated frame; south edge interpreted as porch front
    (Italianate) + square-bay front (Gothic) with walls set back; north protrusion = 1-story rear addition;
    block split at u=-0.6 is interpretation of text+photo.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/91000729.py
model_file: models/montana/ravalli/models-by-gers/48906af7-2806-4faf-adc3-8aadc5ed3e79.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.09503222857143
  lat: 46.51045727142857
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000007000000e9a4ad0015865cc08c2bd3d457414740725aa61515865cc08612770657414740ef8c5b7116865cc07431bc4857414740f4ed6eaf16865cc0e063b0e25441474097da9c9413865cc0a5efda4a54414740d223fc4113865cc03ed6427f57414740e9a4ad0015865cc08c2bd3d457414740
  bbox:
  - -114.0951346
  - 46.5103849
  - -114.0949254
  - 46.5104929
  index_anchor_offset_m: 2.4
---

# 91000729 — Buck, Fred, House

217 Buck St., Stevensville, Ravalli County, Montana.

Status **finished**. GERS `48906af7-2806-4faf-adc3-8aadc5ed3e79`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000729.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- 1 1/2-story, gable-roofed, Gothic Revival portion
- 2-story, hipped-roofed Italianate portion was added later
- small porch nestles between these two large building blocks
- Brick chimneys punctuate the roof at the center of each section
- sheathed with clapboard on all sides except the south, which is covered with weatherboard
- windows are 2-over-2, double-hung units

## Footprint mismatch

Minor: footprint used as-is in rotated frame; south edge interpreted as porch front (Italianate) + square-bay front (Gothic) with walls set back; north protrusion = 1-story rear addition; block split at u=-0.6 is interpretation of text+photo.

## Gaps

- Single front photo; side/rear fenestration inferred
- Heights photo-proportioned (Italianate eave 6.0/hip 7.55, Gothic eave 4.65/peak 8.0); Overture height 4.51m overridden as Gothic-eave-only
- Contributing NE shed not modeled (separate building outside footprint)
- Spoon-carved door / syma-curve molding not modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml._
