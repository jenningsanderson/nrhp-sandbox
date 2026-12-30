---
nrhp_ref: '100002044'
nrhp_refs_all:
- '100002044'
name: Boulder Point Lookout
state: montana
county: Ravalli
county_slug: ravalli
city: Darby
address: 2 mi. NW of West Fork Ranger Station, Boulder Point, Bitterroot National Forest.
gers_id: 5db72624-a8db-4146-807c-b345fe3437e8
status: finished
publishable: true
held_reason: null
lon: -114.28898224
lat: 45.83780388
eave_height_m: 3.32
total_height_m: 7.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100002044.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100002044.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100002044
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Oversized: OSM footprint 7.6x7.2m vs 4.27m cab and ~6.1m catwalk deck. Evidence
    form centered in polygon; footprint not used for cab size.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100002044.py
model_file: models/montana/ravalli/models-by-gers/5db72624-a8db-4146-807c-b345fe3437e8.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.28898224
  lat: 45.83780388
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000e9503c1d7e925cc05d8d47043eeb4640b9af5ea07f925cc0b15d90e33deb46409b3a8f8a7f925cc08e5fd3de3beb4640cbdb6c077e925cc0a6cfb3fe3beb4640e9503c1d7e925cc05d8d47043eeb4640
  bbox:
  - -114.2890397
  - 45.8377646
  - -114.2889422
  - 45.8378301
  index_anchor_offset_m: 0.99
---

# 100002044 — Boulder Point Lookout

2 mi. NW of West Fork Ranger Station, Boulder Point, Bitterroot National Forest., Darby, Ravalli County, Montana.

Status **finished**. GERS `5db72624-a8db-4146-807c-b345fe3437e8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100002044.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- 14 ft. by 14 ft. wood frame building with a pyramidal roof built atop a 10-foot high, log tower
- Simple drop wood siding covers the lower portion of the exterior walls
- entry into the lookout house is located at the north end of the east wall
- Four nine-light windows are located in the wall south of the entry
- remaining three walls each contain five, nine-light, wood windows
- single-flight stairway leads from the northwest corner of the tower base to the catwalk

## Footprint mismatch

Oversized: OSM footprint 7.6x7.2m vs 4.27m cab and ~6.1m catwalk deck. Evidence form centered in polygon; footprint not used for cab size.

## Gaps

- Photos PDF absent: NPS fetch returned 'Unknown Asset' PNG (not a PDF); nomination photos in Text PDF pp.16-17,20-25 used instead, labeled
- Outhouse ~200ft east is contributing but not modeled (matched building only)
- East shutters modeled closed as in 2017 photo; west/north shutters removed in text, not modeled
- Missing west panes/cardboard infill not modeled
- Stair modeled along north face per photos; exact trapdoor landing inferred

## Judge / review summary

_No judge/review summary recorded in index.yaml._
