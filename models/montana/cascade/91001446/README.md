---
nrhp_ref: '91001446'
nrhp_refs_all:
- '91001446'
name: Arvon Block
state: montana
county: Cascade
county_slug: cascade
city: Great Falls
address: 114--116 First Ave. S.
gers_id: b381096d-4db2-477f-8344-ba883f79effa
status: finished
publishable: true
held_reason: null
lon: -111.3048952857143
lat: 47.50382414285714
eave_height_m: 6.71
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001446.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001446.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001446
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/91001446.py
model_file: models/montana/cascade/models-by-gers/b381096d-4db2-477f-8344-ba883f79effa.gltf
index: models/montana/cascade/index.yaml
anchor:
  lon: -111.3048952857143
  lat: 47.50382414285714
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000700000022fb20cb82d35bc02d3e05c078c04740a9f7544e7bd35bc0bccadaa678c0474050c6f8307bd35bc0df89592f86c0474053ea92718cd35bc092ec116a86c04740dc9f8b868cd35bc0d97bf1457bc047403a3defc682d35bc0978c63247bc0474022fb20cb82d35bc02d3e05c078c04740
  bbox:
  - -111.305452
  - 47.503682
  - -111.304394
  - 47.504102
  index_anchor_offset_m: 11.73
---

# 91001446 — Arvon Block

114--116 First Ave. S., Great Falls, Cascade County, Montana.

Status **finished**. GERS `b381096d-4db2-477f-8344-ba883f79effa`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91001446.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- eastern portion arranged as three full stories
- western portion designed as a two story plan above a basement
- false parapet extends to the third story level
- main facade is faced with red brick, other walls are of rubble stone
- eastern part of the building is thirty feet by one hundred feet
- metal cornice trimmed with paired shamrocks and paired brackets

## Gaps

- FOOTPRINT MISMATCH (major): matched polygon 79.6x46.4m is a whole downtown block incl. neighbours; modeled 24x30.5m Arvon sub-block anchored to north street edge, exact E-W position within block inferred.
- Parapet height inferred from 3-story massing/photo; ML 6.71m is block average, not used.
- Sign lettering not modeled (panel only, no photo textures); segmental arches approximated with semicircular arch primitive; adjacent 1-story east tie-in not modeled.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
