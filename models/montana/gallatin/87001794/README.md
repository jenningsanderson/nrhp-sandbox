---
nrhp_ref: '87001794'
nrhp_refs_all:
- '87001794'
name: Gallatin County Courthouse
state: montana
county: Gallatin
county_slug: gallatin
city: Bozeman
address: 301 W. Main
gers_id: 861079b4-dad1-47a5-bb89-25c832a54cf0
status: finished
publishable: true
held_reason: null
lon: -111.0418018
lat: 45.6796098
eave_height_m: 8.33
total_height_m: 14.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001794.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001794.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001794
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: OSM footprint 28.8m E-W x 42.2m N-S with north-side protrusions (central rear bay,
    west wing) — much deeper than text 'square plan'/photo front. Model roots massing in polygon (front
    south, rear masses lower) and flags depth. Overture ML height 8.33m rejected; wing parapet 11.6m/centre
    14.4m by photo proportion.
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87001794.py
model_file: models/montana/gallatin/models-by-gers/861079b4-dad1-47a5-bb89-25c832a54cf0.gltf
index: models/montana/gallatin/index.yaml
---

# 87001794 — Gallatin County Courthouse

301 W. Main, Bozeman, Gallatin County, Montana.

Status **finished**. GERS `861079b4-dad1-47a5-bb89-25c832a54cf0`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001794.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- three-story civic building in the Art Deco style has a square plan
- bronze panel spandrels located at the building floor lines in the window friezes
- three-part facade is symmetrical and consists of a central front entrance
- limestone veneer with a granite base
- Art Deco style stone light bases flank the entrance steps
- flat roof is of built-up material

## Footprint mismatch

OSM footprint 28.8m E-W x 42.2m N-S with north-side protrusions (central rear bay, west wing) — much deeper than text 'square plan'/photo front. Model roots massing in polygon (front south, rear masses lower) and flags depth. Overture ML height 8.33m rejected; wing parapet 11.6m/centre 14.4m by photo proportion.

## Gaps

- Footprint depth 42.2m vs square-plan text (see footprintMismatch); rear masses are footprint-rooted inference
- Overture ML height 8.33m too low for 3 civic stories + raised centre; photo-proportion heights used
- Only one nomination photo (front); side/rear fenestration inferred regular bays
- Inscription lettering represented as band, no text geometry; flagpoles above totalHeightM
- Ramp geometry approximate stepped form

## Judge / review summary

_No judge/review summary recorded in index.yaml._
