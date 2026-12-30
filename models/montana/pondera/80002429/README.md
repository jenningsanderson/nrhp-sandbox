---
nrhp_ref: '80002429'
nrhp_refs_all:
- '80002429'
name: Conrad City Hall
state: montana
county: Pondera
county_slug: pondera
city: Conrad
address: 15 4th Ave., SW
gers_id: cdbbaac3-ddc5-4d6b-ad9a-d8b80de806f2
status: finished
publishable: true
held_reason: null
lon: -111.94780457272728
lat: 48.16956505454546
eave_height_m: 5.65
total_height_m: 9.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002429.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002429.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002429
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: 'MAJOR: Overture ML polygon 53x41m bbox is a merged block of several downtown buildings,
    not Conrad City Hall. Model is evidence form only (11.5m front from 12ft pilaster spacing x 23m deep
    photo ratio), centred on footprint centroid, front SSW; rest of polygon left empty. Exact siting unverified.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/80002429.py
model_file: models/montana/pondera/models-by-gers/cdbbaac3-ddc5-4d6b-ad9a-d8b80de806f2.gltf
index: models/montana/pondera/index.yaml
anchor:
  lon: -111.94780457272728
  lat: 48.16956505454546
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000b00000078c4d78dadfc5bc0f0202c19b61548400c5064f7aefc5bc088821953b0154840c951256fa5fc5bc0e954432cac154840716eb834a3fc5bc0c1882249b5154840c9c452c9a5fc5bc02c39dd68b6154840047e4397a6fc5bc09e5c5320b3154840ce7b52dca7fc5bc04b1641adb3154840e08dbbf7a6fc5bc01f436c55b7154840df56d526a9fc5bc0ba49b148b8154840eaa2320faafc5bc098231a93b415484078c4d78dadfc5bc0f0202c19b6154840
  bbox:
  - -111.9481791
  - 48.1693168
  - -111.9474613
  - 48.1696864
  index_anchor_offset_m: 9.03
---

# 80002429 — Conrad City Hall

15 4th Ave., SW, Conrad, Pondera County, Montana.

Status **finished**. GERS `cdbbaac3-ddc5-4d6b-ad9a-d8b80de806f2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80002429.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- frame construction with a brick veneer
- front facade is adorned in a two color brick scheme with raised pilasters separating the facade into bays
- exterior brick is a fired brick of light tan color with a darker brick used to highlight ornamental details
- pilasters are spaced approximately twelve feet on center
- second story windows are arched wood sash windows
- front entrance doors have a flat arch of dark brick with a brick keystone above them

## Footprint mismatch

MAJOR: Overture ML polygon 53x41m bbox is a merged block of several downtown buildings, not Conrad City Hall. Model is evidence form only (11.5m front from 12ft pilaster spacing x 23m deep photo ratio), centred on footprint centroid, front SSW; rest of polygon left empty. Exact siting unverified.

## Gaps

- MAJOR footprint mismatch: ML polygon is merged downtown block; model evidence form 11.5x23m centred on centroid, front SSW parallel to long street edge - exact siting within block unverified.
- Depth 23m from photo side/front ratio, not text; parapet 8.6m/panel 9.05m photo proportion, Overture ML 5.65m rejected.
- West side fenestration inferred (adjacent building in photo); lean-to size/position approximate from photo p.3.
- Signage as blank panel.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
