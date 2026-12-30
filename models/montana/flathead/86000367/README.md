---
nrhp_ref: '86000367'
nrhp_refs_all:
- '86000367'
name: Saint Mary Ranger Station
state: montana
county: Flathead
county_slug: flathead
city: West Glacier
address: E end of Upper Saint Mary Lake
gers_id: b2c6adc1-bf8f-4fd1-8407-7bfce3e9f522
status: finished
publishable: true
held_reason: null
lon: -113.42860742
lat: 48.73768388
eave_height_m: 6.87
total_height_m: 7.62
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000367.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000367.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000367
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'MAJOR: Overture footprint is a 20.2x12.7m polygon classed garage — merged ranger-station
    complex or wrong building — versus text 27x27ft (8.2x8.2m) cabin. Sculpted evidence form 8.2x8.2m
    centred in footprint, ridge along footprint long axis with front NE inferred (facing Upper Saint Mary
    Lake); position/orientation within polygon unverified. Overture heights 6.87/11.33m rejected for text
    25ft (7.…'
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86000367.py
model_file: models/montana/flathead/models-by-gers/b2c6adc1-bf8f-4fd1-8407-7bfce3e9f522.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -113.42860742
  lat: 48.73768388
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000050000000ac105346c5b5cc0da988d846c5e48402610c017705b5cc0205388916f5e48400767a66a715b5cc06ffc3f3d6c5e484015aea29a6d5b5cc006f69848695e48400ac105346c5b5cc0da988d846c5e4840
  bbox:
  - -113.4287974
  - 48.737588
  - -113.4284792
  - 48.7377798
  index_anchor_offset_m: 2.29
---

# 86000367 — Saint Mary Ranger Station

E end of Upper Saint Mary Lake, West Glacier, Flathead County, Montana.

Status **finished**. GERS `b2c6adc1-bf8f-4fd1-8407-7bfce3e9f522`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000367.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- measures rougly 27x27', is twostory (about 25' high), and is of log-on-log construction
- Corners are double saddle notched
- regular gable of pole construction and is sharply inclined
- Shingles are cedar
- brick stove chimney runs up through the center
- windows are one-over-one double-hung, and there are front and rear doors

## Footprint mismatch

MAJOR: Overture footprint is a 20.2x12.7m polygon classed garage — merged ranger-station complex or wrong building — versus text 27x27ft (8.2x8.2m) cabin. Sculpted evidence form 8.2x8.2m centred in footprint, ridge along footprint long axis with front NE inferred (facing Upper Saint Mary Lake); position/orientation within polygon unverified. Overture heights 6.87/11.33m rejected for text 25ft (7.62m) ridge.

## Gaps

- Cabin position/orientation inside merged footprint unverified
- Shed/barn/outhouse in Photos PDF are other resources, not modeled
- Chinking/log texture simplified to course strips

## Judge / review summary

_No judge/review summary recorded in index.yaml._
