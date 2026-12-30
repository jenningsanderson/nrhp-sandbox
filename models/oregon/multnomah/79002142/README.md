---
nrhp_ref: '79002142'
nrhp_refs_all:
- '79002142'
- '79002136'
name: Multnomah County Courthouse
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1021 SW 4th Ave.
gers_id: 64ecdd7f-fb33-4882-afe2-18559454939e
status: finished
publishable: true
held_reason: null
lon: -122.67820595
lat: 45.51634765
eave_height_m: 30.0
total_height_m: 32.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002142.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002142.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002142
  review: pipeline/manual-review/79002142-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: HELD footprint 3685m2/79x78m exceeds 160ft-square (2378m2) courthouse and fills
    light court/grounds; oversize merged polygon
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: held — HELD footprint 3685m2/79x78m exceeds 160ft-square (2378m2)
    courthouse and fills light court/grounds; oversize merged polygon | Verdict: held confirmed. Section
    7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.'
sculpt: sculpt.py
source_script: pipeline/manual/79002142.py
model_file: models/oregon/multnomah/models-by-gers/64ecdd7f-fb33-4882-afe2-18559454939e.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67820595
  lat: 45.51634765
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000006000000452c62d861ab5ec0b6bddd921cc246400fd7c5c86dab5ec09b9141ee22c2464066b15e5672ab5ec06873412212c246406666666666ab5ec0839fddc60bc246406886432564ab5ec07f390e1714c24640452c62d861ab5ec0b6bddd921cc24640
  bbox:
  - -122.6788536
  - 45.5159844
  - -122.677847
  - 45.516691
  index_anchor_offset_m: 10.23
---

# 79002142 — Multnomah County Courthouse

1021 SW 4th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `64ecdd7f-fb33-4882-afe2-18559454939e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002142.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

HELD footprint 3685m2/79x78m exceeds 160ft-square (2378m2) courthouse and fills light court/grounds; oversize merged polygon

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: held — HELD footprint 3685m2/79x78m exceeds 160ft-square (2378m2) courthouse and fills light court/grounds; oversize merged polygon | Verdict: held confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.
