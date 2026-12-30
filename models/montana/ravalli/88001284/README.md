---
nrhp_ref: '88001284'
nrhp_refs_all:
- '88001284'
name: Lagerquist, John, House
state: montana
county: Ravalli
county_slug: ravalli
city: Hamilton
address: 701 N. Fourth St.
gers_id: d37a8318-0d57-42f0-8b7a-a5dcd0ec4ddf
status: finished
publishable: true
held_reason: null
lon: -114.16134714615386
lat: 46.25329265384615
eave_height_m: 4.95
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001284.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001284.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001284
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: 'Major: footprint 19.0x13.3m complex polygon includes a west block (probably the
    contributing barn or merged neighbour) not part of the house massing in photo/text; house sculpted
    in east portion (front x~10 to back porch x~-5.1), west block left empty. South/north bay protrusions
    approximate footprint notches.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/88001284.py
model_file: models/montana/ravalli/models-by-gers/d37a8318-0d57-42f0-8b7a-a5dcd0ec4ddf.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.16134714615386
  lat: 46.25329265384615
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000d000000b1868bdc538a5cc0bcc161b36d204740c8f03389558a5cc05d5d047c6d20474045292158558a5cc0f9895ea16a20474081446ee1548a5cc0700278b06a204740406ce9d1548a5cc0a67796c56920474071106388528a5cc065123f106a204740ee8d6b8d528a5cc076ab425e6a2047409b36887b518a5cc0e1197e816a204740b8c260a3518a5cc0fe6e70d86c20474094a12aa6528a5cc0bc7fe2b66c204740d05db7ad528a5cc0e688c6246d204740c3ac61d0538a5cc0519bddff6c204740b1868bdc538a5cc0bcc161b36d204740
  bbox:
  - -114.1614707
  - 46.2532279
  - -114.1612233
  - 46.2533478
  index_anchor_offset_m: 0.66
---

# 88001284 — Lagerquist, John, House

701 N. Fourth St., Hamilton, Ravalli County, Montana.

Status **finished**. GERS `d37a8318-0d57-42f0-8b7a-a5dcd0ec4ddf`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88001284.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- 1% story, wood frame house resting on a random ashlar foundation
- full width hip roof, front porch supported by wood Doric columns and lattice work infill underneath the porch
- siding is narrow clapboard, 3" exposure, with vertical corner trim
- bracket detail is seen in the peak of the gable and gable bays
- basic rectilinear plan has shallow, projecting, square bays to the south and north
- fixed cottage window with a transom lite with narrow, double hung windows to either side in the projecting bays

## Footprint mismatch

Major: footprint 19.0x13.3m complex polygon includes a west block (probably the contributing barn or merged neighbour) not part of the house massing in photo/text; house sculpted in east portion (front x~10 to back porch x~-5.1), west block left empty. South/north bay protrusions approximate footprint notches.

## Gaps

- Only east+south visible in photo; north bay/rear inferred from text
- Siding colour unknown from B&W photo (light neutral chosen)
- Gable scroll/spindle motif abstracted as fan disc
- West footprint block identity unverified — barn not modelled
- Chimney heights/positions approximate

## Judge / review summary

_No judge/review summary recorded in index.yaml._
