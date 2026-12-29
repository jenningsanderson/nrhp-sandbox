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
lon: -114.0950314
lat: 46.5104356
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
