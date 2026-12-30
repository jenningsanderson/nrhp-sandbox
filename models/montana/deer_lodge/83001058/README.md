---
nrhp_ref: '83001058'
nrhp_refs_all:
- '83001058'
name: Barich Block
state: montana
county: Deer Lodge
county_slug: deer_lodge
city: Anaconda
address: 416-420 E. Park Ave.
gers_id: 472e103c-5ece-443b-b1db-cb030ff95815
status: finished
publishable: true
held_reason: null
lon: -112.95242628333334
lat: 46.129714283333335
eave_height_m: 5.0
total_height_m: 9.75
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001058.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001058.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001058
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
  footprint_mismatch: OSM footprint is a 30.7x14.5m rotated rectangle with a cut SE corner; facade modelled
    on the 14.5m SE short edge (photo width:height) with depth NW, main block 25m + lower rear CMU garage
    to 29.5m. Cut corner not reproduced exactly. Manifest height 5.0m area-default rejected for 8.6m parapet/9.75m
    pediment by photo proportion.
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/83001058.py
model_file: models/montana/deer_lodge/models-by-gers/472e103c-5ece-443b-b1db-cb030ff95815.gltf
index: models/montana/deer_lodge/index.yaml
anchor:
  lon: -112.95242628333334
  lat: 46.129714283333335
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/missoula-singles-churn/phase1b.json
  footprint_wkb_hex: 01030000000100000006000000d724896ff23c5cc02383dc4598104740de431db1f13c5cc0e62a71789c1047409998d30af83c5cc09d1617a29e10474093793fc9f83c5cc0db6e826f9a1047400087f5ebf33c5cc04182e2c798104740d724896ff23c5cc02383dc4598104740
  bbox:
  - -112.9526847
  - 46.129647
  - -112.9522517
  - 46.1298411
  index_anchor_offset_m: 4.61
---

# 83001058 — Barich Block

416-420 E. Park Ave., Anaconda, Deer Lodge County, Montana.

Status **finished**. GERS `472e103c-5ece-443b-b1db-cb030ff95815`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/83001058.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- combination brick and granite second floor facade
- facade is symmetrical above the summer beam and of tri-partite design
- brick segmental arch with granite imposts and a granite keystone with the inscription "1893"
- Vertical divisions in the facade are terminated by a bollard shaped granite pinnacle atop the granite coping
- small planar segmental pediment in the blocking course of the central bay
- concrete masonry unit garage of recent construction is an addition at the rear

## Footprint mismatch

OSM footprint is a 30.7x14.5m rotated rectangle with a cut SE corner; facade modelled on the 14.5m SE short edge (photo width:height) with depth NW, main block 25m + lower rear CMU garage to 29.5m. Cut corner not reproduced exactly. Manifest height 5.0m area-default rejected for 8.6m parapet/9.75m pediment by photo proportion.

## Gaps

- BLOCK lettering and 1893 inscription as inset panels, not letter geometry
- Side/rear fenestration inferred (no photos)
- Ground-floor storefronts as altered/boarded in 1982 photo; original storefront unknown
- Height by photo proportion, not surveyed

## Judge / review summary

_No judge/review summary recorded in index.yaml._
