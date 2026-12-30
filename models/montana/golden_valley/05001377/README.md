---
nrhp_ref: '05001377'
nrhp_refs_all:
- '05001377'
name: Adams Hotel
state: montana
county: Golden Valley
county_slug: golden_valley
city: Lavina
address: 1 Main St.
gers_id: f12cb2ab-2e58-407d-a6ac-a12501f865ed
status: finished
publishable: true
held_reason: null
lon: -108.93834340000001
lat: 46.29546626
eave_height_m: 5.21
total_height_m: 8.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001377.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001377.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001377
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Minor: ML rectangle 24.6x18.1m used as-is; nominated trapezoid (angled north wall,
    west wall 10ft longer than east) is not captured by ML polygon. East porch projects beyond footprint
    wall line.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/05001377.py
model_file: models/montana/golden_valley/models-by-gers/f12cb2ab-2e58-407d-a6ac-a12501f865ed.gltf
index: models/montana/golden_valley/index.yaml
anchor:
  lon: -108.93834340000001
  lat: 46.29546626
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000005000000a1e69ab80b3c5bc017c2c5e5d325474063d0aee7103c5bc0db334b02d4254740da48c8f6103c5bc0ba13ecbfce254740185fb4c70b3c5bc0f6a166a3ce254740a1e69ab80b3c5bc017c2c5e5d3254740
  bbox:
  - -108.9385354
  - 46.2953686
  - -108.9382154
  - 46.2955325
  index_anchor_offset_m: 3.02
---

# 05001377 — Adams Hotel

1 Main St., Lavina, Golden Valley County, Montana.

Status **finished**. GERS `f12cb2ab-2e58-407d-a6ac-a12501f865ed`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/05001377.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- large, two-story, wood-frame building with a sandstone foundation
- trapezoid footprint: in order to create the illusion that the hotel is parallel to the railroad, the north wall is constructed at an irregular angle
- shed roof has a parapet wall around the south, east, and north sides
- pair of decorative towers that frame the hotel's painted sign boards
- decorative pent roof with exposed brackets runs the length of the east and north elevations
- front (east) elevation contains a full-length open porch

## Footprint mismatch

Minor: ML rectangle 24.6x18.1m used as-is; nominated trapezoid (angled north wall, west wall 10ft longer than east) is not captured by ML polygon. East porch projects beyond footprint wall line.

## Gaps

- Trapezoid plan not in ML footprint (see footprintMismatch)
- Parapet/tower heights by photo proportion; Overture ML 5.21m rejected, manifest total 9.09m too high
- Balcony balustrade dismantled at nomination, omitted; porch columns round per original (telephone-pole replacements in photo)
- Sign lettering represented as painted band only, no letter geometry; east board blank per text
- West rear opening order approximated from S7 list

## Judge / review summary

_No judge/review summary recorded in index.yaml._
