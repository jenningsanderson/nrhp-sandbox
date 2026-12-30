---
nrhp_ref: '00000047'
nrhp_refs_all:
- '00000047'
name: Simons Block
state: montana
county: Missoula
county_slug: missoula
city: Missoula
address: 314 N. Higgins Ave.
gers_id: 4ed213fa-50bd-4276-af6c-3f3f6d85ad11
status: finished
publishable: true
held_reason: null
lon: -113.99346974999999
lat: 46.87243141666667
eave_height_m: 10.48
total_height_m: 10.48
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000047.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000047.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000047
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: true
  footprint_mismatch: 'Minor: OSM rectangle 12.65x30.8m includes the one-story rear carriage-house addition;
    main 2-story block (22.6m) vs addition split is interpretation. Footprint otherwise fits.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/00000047.py
model_file: models/montana/missoula/models-by-gers/4ed213fa-50bd-4276-af6c-3f3f6d85ad11.gltf
index: models/montana/missoula/index.yaml
anchor:
  lon: -113.99346974999999
  lat: 46.87243141666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000060000004d92f826977f5cc09c1320afac6f4740be614788977f5cc03d6d437bab6f474074aecd6b917f5cc0757808e3a76f4740f8d73c58907f5cc07f00ad54ab6f47404eac9d72967f5cc0dcb4beedae6f47404d92f826977f5cc09c1320afac6f4740
  bbox:
  - -113.9936238
  - 46.872311
  - -113.9931851
  - 46.8725259
  index_anchor_offset_m: 5.18
---

# 00000047 — Simons Block

314 N. Higgins Ave., Missoula, Missoula County, Montana.

Status **finished**. GERS `4ed213fa-50bd-4276-af6c-3f3f6d85ad11`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/00000047.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-story, Western commercial style masonry building
- flat roof with a dentilated parapet and stepped sides
- design is broken into two frontal bays and six side bays; at the rear there is a one-story masonry addition
- corner, banded pilasters extending above the roof line with concrete capitals
- roof cornice consists of alternating rows of raised stretcher courses and masonry dentilation
- five second-floor windows are in three groupings

## Footprint mismatch

Minor: OSM rectangle 12.65x30.8m includes the one-story rear carriage-house addition; main 2-story block (22.6m) vs addition split is interpretation. Footprint otherwise fits.

## Gaps

- South party-wall windows inferred (adjacent building obscures); kept minimal.
- Steel runway/stair over addition roof simplified to railing; winding stair not modeled.
- Sign lettering not modeled (sign band geometry only). Interior/skylight wells not modeled beyond roof skylight boxes.
- Main/addition depth split at 22.6m inferred from six side bays + photos.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
