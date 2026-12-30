---
nrhp_ref: '80002422'
nrhp_refs_all:
- '80002422'
name: Jefferson County Courthouse
state: montana
county: Jefferson
county_slug: jefferson
city: Boulder
address: 200 Centennial Ave.
gers_id: 20e658ce-fd8c-47de-8507-cbbb09c9b388
status: finished
publishable: true
held_reason: null
lon: -112.12182910000001
lat: 46.23623228
eave_height_m: 9.97
total_height_m: 18.95
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002422.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002422.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002422
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: 'Minor: Overture rotated rectangle (20.85x17.95m) used as-is; tower projection/offset
    and rear turret placement interpreted from photo+text (turrets not in footprint). Eave 8.7m by photo
    proportion vs Overture 9.97m (above eave); total 18.95m kept.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/80002422.py
model_file: models/montana/jefferson/models-by-gers/20e658ce-fd8c-47de-8507-cbbb09c9b388.gltf
index: models/montana/jefferson/index.yaml
anchor:
  lon: -112.12182910000001
  lat: 46.23623228
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000005000000997dc3e9c9075cc0d43373373e1e4740fc1c1f2dce075cc0e5982cee3f1e4740ae934440cf075cc017a53ad33a1e474080947dfcca075cc07280aa1b391e4740997dc3e9c9075cc0d43373373e1e4740
  bbox:
  - -112.1220246
  - 46.2361178
  - -112.1216988
  - 46.236326
  index_anchor_offset_m: 2.76
---

# 80002422 — Jefferson County Courthouse

200 Centennial Ave., Boulder, Jefferson County, Montana.

Status **finished**. GERS `20e658ce-fd8c-47de-8507-cbbb09c9b388`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80002422.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two and one-half story red brick structure
- sandstone quoins at the corners of the building
- sandstone foundation extending approximately four feet above the ground
- main entry is on the south
- large semi-circular arch of sandstone with an elongated keystone
- tall square tower culminating in four gables and is capped by an octagonal spire

## Footprint mismatch

Minor: Overture rotated rectangle (20.85x17.95m) used as-is; tower projection/offset and rear turret placement interpreted from photo+text (turrets not in footprint). Eave 8.7m by photo proportion vs Overture 9.97m (above eave); total 18.95m kept.

## Gaps

- Only one nomination photo (south front + east side); west/north fenestration inferred by symmetry/text
- Clock faces modelled from photo though text says front clock removed
- Roof upper hip form approximated from photo; quasi-mansard profile simplified
- Stone lower tower is trim-material approximation, no rustication geometry

## Judge / review summary

_No judge/review summary recorded in index.yaml._
