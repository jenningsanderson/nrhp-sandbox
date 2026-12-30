---
nrhp_ref: '10000133'
nrhp_refs_all:
- '10000133'
name: Kiwanis Meeting Hall
state: montana
county: Hill
county_slug: hill
city: Havre
address: 17863 Beaver Creek Rd.
gers_id: 5c7cd8f6-14d1-4350-ba03-cb0c90b123c5
status: finished
publishable: true
held_reason: null
lon: -109.66446991999999
lat: 48.29374328
eave_height_m: 6.52
total_height_m: 5.26
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000133.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000133.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000133
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: 'MAJOR: ML footprint 21.7x15.8m with long axis N-S vs nomination 16.0x7.4m (52''6
    x 24''4 incl. kitchen) E-W facing west - roughly double width and rotated 90 degrees. Model is evidence
    form centered on footprint centroid; most of polygon left empty.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/10000133.py
model_file: models/montana/hill/models-by-gers/5c7cd8f6-14d1-4350-ba03-cb0c90b123c5.gltf
index: models/montana/hill/index.yaml
anchor:
  lon: -109.66446991999999
  lat: 48.29374328
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000430477fb876a5bc0fee208089c2548403728ab33886a5bc00dd7b49c95254840d485b3b6846a5bc0d7f1046795254840aac1ea7e846a5bc0c8fd58d29b254840430477fb876a5bc0fee208089c254840
  bbox:
  - -109.6645631
  - 48.2936219
  - -109.6643369
  - 48.2938242
  index_anchor_offset_m: 2.68
---

# 10000133 — Kiwanis Meeting Hall

17863 Beaver Creek Rd., Havre, Hill County, Montana.

Status **finished**. GERS `5c7cd8f6-14d1-4350-ba03-cb0c90b123c5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/10000133.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- measures twenty-four feet, four inches wide by thirty-eight feet, four inches long
- eastwest oriented, rectangular, gable roofed, single story wood-frame building with a porch and main entrance faces west towards Beaver Creek
- fourteen-foot, two-inch square historic kitchen room extends from the east end
- roof, a 6:12 pitch, consists of halved logs
- walls infilled between the posts, halved logs staggered vertically with one layer on the interior and one on the exterior
- three paired nine-light windows on the south elevation, three paired four-light windows on the north elevation, two paired six-light windows on the east elevation and two paired nine-light windows on the west elevation

## Footprint mismatch

MAJOR: ML footprint 21.7x15.8m with long axis N-S vs nomination 16.0x7.4m (52'6 x 24'4 incl. kitchen) E-W facing west - roughly double width and rotated 90 degrees. Model is evidence form centered on footprint centroid; most of polygon left empty.

## Gaps

- TEXT-ONLY: Photos PDF is NPS placeholder (1 page, NRHP_PDF_Placeholder_Blurb); no nomination photos viewed
- MAJOR footprint mismatch (see footprintMismatch); model centered on ML centroid, exact siting unverified
- Overture ML heights 6.52/9.72m rejected for single-story hall; eave 3.4m estimated, ridge 5.26m from stated 6:12 pitch
- Porch depth (1.8m) and window sizes estimated - text gives counts/types, not dimensions; 2009 plywood ramp not modeled, original stoop shown
- Kitchen extension assumed centered on east end with same eave line; text does not state offset

## Judge / review summary

_No judge/review summary recorded in index.yaml._
