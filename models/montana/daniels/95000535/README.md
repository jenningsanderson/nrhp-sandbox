---
nrhp_ref: '95000535'
nrhp_refs_all:
- '95000535'
name: Daniels County Courthouse
state: montana
county: Daniels
county_slug: daniels
city: Scobey
address: 213 Main St.
gers_id: 06fbd80c-76b6-4e78-a6da-a09af08095a3
status: finished
publishable: true
held_reason: null
lon: -105.42065584545453
lat: 48.7908212
eave_height_m: 5.88
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000535.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000535.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000535
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: 'MAJOR: Overture polygon ~33x26m irregular, merged with adjoining E/N buildings
    (1-story neighbours in photos). Evidence form ~16m front x 20m deep aligned to footprint east-edge
    direction and inset west; remainder of polygon left empty.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/95000535.py
model_file: models/montana/daniels/models-by-gers/06fbd80c-76b6-4e78-a6da-a09af08095a3.gltf
index: models/montana/daniels/index.yaml
anchor:
  lon: -105.42065584545453
  lat: 48.7908212
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000b000000c32ee5d7ea5a5ac007ea9447376548403aec191deb5a5ac0a7ad11c13865484012efa595e75a5ac0125ecce03965484083482b63e85a5ac0ce2e84413e654840f1a611e9ed5a5ac02e0fe37f3c6548402d1e83baed5a5ac02fcd63833b654840a9392f04ef5a5ac08341881a3b6548407afd497cee5a5ac0fbf3233438654840daacfa5ced5a5ac05a86938f38654840e65ab400ed5a5ac0f0c16b9736654840c32ee5d7ea5a5ac007ea944737654840
  bbox:
  - -105.4208384
  - 48.7907285
  - -105.4203848
  - 48.7909624
  index_anchor_offset_m: 4.36
---

# 95000535 — Daniels County Courthouse

213 Main St., Scobey, Daniels County, Montana.

Status **finished**. GERS `06fbd80c-76b6-4e78-a6da-a09af08095a3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/95000535.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two and a half story, wooden frame building
- long, two and a half-story gable roofed mass composes the south half, while the north half is flat roofed and two stories
- building presents a clapboard false front to the street
- full width, open, two-story porch with square wooden columns
- original pair of windows, once centered in the false front, and now offset in the south portion
- primary entrance set off-center to the north

## Footprint mismatch

MAJOR: Overture polygon ~33x26m irregular, merged with adjoining E/N buildings (1-story neighbours in photos). Evidence form ~16m front x 20m deep aligned to footprint east-edge direction and inset west; remainder of polygon left empty.

## Gaps

- Porch sign-panel lettering omitted (blank panels)
- North-half stucco vs south clapboard not differentiated by material (single wall material)
- Interior/floor-plan detail not modelled
- Heights by photo proportion; Overture ML 5.88m rejected

## Judge / review summary

_No judge/review summary recorded in index.yaml._
