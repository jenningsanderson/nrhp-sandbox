---
nrhp_ref: '81000345'
nrhp_refs_all:
- '81000345'
name: Springhill School
state: montana
county: Gallatin
county_slug: gallatin
city: Belgrade
address: NE of Belgrade
gers_id: fa5fe3da-1bfd-47d1-8868-c98c0a3721c6
status: finished
publishable: true
held_reason: null
lon: -111.0352247
lat: 45.839111
eave_height_m: 4.33
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000345.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000345.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000345
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'MAJOR: Overture ML polygon 9.15x20.76m is far deeper than photo evidence (side
    wall ~1.35x front width, three windows spanning most of side => ~12.4m deep). Sculpted 9.0x12.35m
    evidence form anchored on footprint north edge; southern ~8m of polygon left empty. Do not fabricate
    to fit polygon.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/81000345.py
model_file: models/montana/gallatin/models-by-gers/fa5fe3da-1bfd-47d1-8868-c98c0a3721c6.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.0352124
  lat: 45.83909234
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000005000000dfc14f1c40c25bc01aa144f064eb46405c56613340c25bc0f30ea6176beb464061df4e2242c25bc0115663096beb4640e44a3d0b42c25bc038e801e264eb4640dfc14f1c40c25bc01aa144f064eb4640
  bbox:
  - -111.0352865
  - 45.8390162
  - -111.035163
  - 45.8392057
  index_anchor_offset_m: 2.27
---

# 81000345 — Springhill School

NE of Belgrade, Belgrade, Gallatin County, Montana.

Status **finished**. GERS `fa5fe3da-1bfd-47d1-8868-c98c0a3721c6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000345.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- basic one room school house form
- two doors - for male and female coatrooms - separated by two small windows on the north wall
- three spaced windows on both the east and west walls
- school, teacherage frame and clapboard construction
- small teacherage and two outdoor privies located to the southeast

## Footprint mismatch

MAJOR: Overture ML polygon 9.15x20.76m is far deeper than photo evidence (side wall ~1.35x front width, three windows spanning most of side => ~12.4m deep). Sculpted 9.0x12.35m evidence form anchored on footprint north edge; southern ~8m of polygon left empty. Do not fabricate to fit polygon.

## Gaps

- Rear (south) elevation unseen: one centered window and gable vent inferred.
- Roof material/color not stated; snow-covered in photo, modeled mid-grey.
- Teacherage and two privies southeast of school not modeled - matched building only.
- Chimney pipe top ~7.7m exceeds 6.8m roof peak; totalHeightM is roof peak.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
