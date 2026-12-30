---
nrhp_ref: '11000526'
nrhp_refs_all:
- '11000526'
name: Target Range Elementary School
state: montana
county: Missoula
county_slug: missoula
city: Missoula
address: 4095 South Ave. W.
gers_id: 7dbba0c0-65ee-4615-a3b5-e0e0f9047a34
status: finished
publishable: true
held_reason: null
lon: -114.08057192142857
lat: 46.848188549999996
eave_height_m: 4.36
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000526.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000526.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000526
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: 'MAJOR: Overture footprint 161x83m is the whole modern school complex incl. 1992
    school, not the historic building (~18x16m: 1907 25x45ft + 1949 brick 36x30ft + additions). Sculpted
    evidence form only, centred on footprint centroid; placement within complex unverified from footprint
    alone.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/11000526.py
model_file: models/montana/missoula/models-by-gers/7dbba0c0-65ee-4615-a3b5-e0e0f9047a34.gltf
index: models/montana/missoula/index.yaml
anchor:
  lon: -114.08057192142857
  lat: 46.848188549999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000001c00000056174bec35855cc02332ace28d6c474038cd4c7a29855cc0d56652f98d6c474014538e6e29855cc0412e71e4816c474077cfcb7223855cc0cfe858ef816c4740dc0a067c23855cc012e797778b6c4740fa68cc7f23855cc0c99ef3098f6c474033558be31b855cc0ab5736188f6c47404b9759df1b855cc04285d9ba8a6c47406458c51b19855cc0bf02e2bf8a6c4740c477071d19855cc0f42911f28b6c4740d0b52fa017855cc0b26895f48b6c4740128eb4af17855cc01c30fe6c9a6c474027beda511c855cc0b7f4c3639a6c47404b21904b1c855cc025d7039c946c4740dc7d33d623855cc0199f138c946c4740eeba12dc23855cc0109ce9149a6c47407912c7702b855cc09923d0059a6c474025146c6d2b855cc05f73b3e4966c474037f28af12b855cc0cbb3dce3966c4740ae539bee2b855cc0251fbb0b946c4740d0aae0012f855cc014e2db05946c4740ac472b082f855cc0c9d57e219a6c4740f7cf2e3a34855cc0649a44189a6c4740b0f2ba3434855cc0a2b030e9946c47403b67b04e3a855cc07e3672dd946c47402a2ad1483a855cc0c36bf2ef8e6c4740b5368ded35855cc0fe277ff78e6c474056174bec35855cc02332ace28d6c4740
  bbox:
  - -114.0816838
  - 46.847714
  - -114.079567
  - 46.8484627
  index_anchor_offset_m: 23.72
---

# 11000526 — Target Range Elementary School

4095 South Ave. W., Missoula, Missoula County, Montana.

Status **finished**. GERS `7dbba0c0-65ee-4615-a3b5-e0e0f9047a34`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/11000526.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- constructed in 1907 as a wooden, front-gabled two-room schoolhouse
- original two-room section is wood frame and measures 25 feet by 45 feet and the attached brick addition measures 35 feet by 30 feet
- square bell tower is elevated above the ridgeline on a tapered pedestal, and is enclosed with wood vents and capped with an overhanging pyramidal roof and tall metal lightening rod
- walls are sided with horizontal wood drop siding ... all painted white
- brick addition, completed in 1949, measures 36 feet by 30 feet and is attached to the west elevation
- front-facing gable roof is clad with green asphalt shingles and decorative stickwork adorns the peak

## Footprint mismatch

MAJOR: Overture footprint 161x83m is the whole modern school complex incl. 1992 school, not the historic building (~18x16m: 1907 25x45ft + 1949 brick 36x30ft + additions). Sculpted evidence form only, centred on footprint centroid; placement within complex unverified from footprint alone.

## Gaps

- Photos PDF Unknown Asset placeholder, but Text PDF contains photo set (pp.63-85 viewed) + full Section 7 read
- MAJOR footprint mismatch (see footprintMismatch); model centred on modern-complex centroid, true historic position is west portion - coordinator must reposition
- Heights estimated (1907 eave 4.1/ridge 6.9; brick eave 5.7/hip 7.5; bell cap 9.6/rod 10.4); no text heights
- White siding is trim-material overlay on brick wall material (4-material limit); stickwork simplified to vent + vertical rays

## Judge / review summary

_No judge/review summary recorded in index.yaml._
