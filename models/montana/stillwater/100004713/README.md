---
nrhp_ref: '100004713'
nrhp_refs_all:
- '100004713'
name: Dean School
state: montana
county: Stillwater
county_slug: stillwater
city: Dean
address: 1367 Nye Rd.
gers_id: 2de83d94-5704-4053-be55-0a513ef12d65
status: finished
publishable: true
held_reason: null
lon: -109.69021860000001
lat: 45.4042412
eave_height_m: 5.0
total_height_m: 8.95
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004713.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004713.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004713
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: Overture ML footprint 7.7x9.4m is undersized vs nominated 11.6x12.2m (38x40ft);
    evidence dimensions centred on footprint centroid, north facade to Nye Rd. Model will overhang the
    ML polygon on all sides.
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100004713.py
model_file: models/montana/stillwater/models-by-gers/2de83d94-5704-4053-be55-0a513ef12d65.gltf
index: models/montana/stillwater/index.yaml
anchor:
  lon: -109.69021860000001
  lat: 45.4042412
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000050000008a7780272d6c5bc092cb7f48bfb3464042b115342d6c5bc005a73e90bcb3464049bc3c9d2b6c5bc064af777fbcb346407940d9942b6c5bc0c24f1c40bfb346408a7780272d6c5bc092cb7f48bfb34640
  bbox:
  - -109.690259
  - 45.40419
  - -109.69016
  - 45.404275
  index_anchor_offset_m: 1.17
---

# 100004713 — Dean School

1367 Nye Rd., Dean, Stillwater County, Montana.

Status **finished**. GERS `2de83d94-5704-4053-be55-0a513ef12d65`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100004713.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- wood frame one-story, one-room school building with attached teacherage
- measuring 40 feet north/south by 38 feet east/west
- mortared sandstone foundation
- multiple hipped roofs
- square pyramidal hip roof belfry
- central projecting low-slope hipped roof porch entry

## Footprint mismatch

Overture ML footprint 7.7x9.4m is undersized vs nominated 11.6x12.2m (38x40ft); evidence dimensions centred on footprint centroid, north facade to Nye Rd. Model will overhang the ML polygon on all sides.

## Gaps

- Photos PDF not digitized (placeholder); used Text-PDF embedded photos pp.36-43
- Heights photo-proportioned (eave 3.7m, ridge 6.4m, belfry 8.95m); no Overture height
- Garage/outbuilding east is a separate contributing resource, not modeled
- Sign lettering not modeled (sign board only); ramp simplified to stepped slab

## Judge / review summary

_No judge/review summary recorded in index.yaml._
