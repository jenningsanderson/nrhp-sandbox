---
nrhp_ref: '87001237'
nrhp_refs_all:
- '87001237'
name: Glidden Mercantile
state: montana
county: Carbon
county_slug: carbon
city: Bridger
address: 102 N. Main
gers_id: 6e782de1-3187-48d3-9a76-c9f0e43d7a1f
status: finished
publishable: true
held_reason: null
lon: -108.91468757777778
lat: 45.29594367777778
eave_height_m: 6.45
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001237.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001237.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001237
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
  footprint_mismatch: 'MAJOR: Microsoft ML footprint 44.3x24.1m merges main block + rear warehouse/storehouse
    + neighbours. East edge (17.9m) taken as true front width; main depth 27.9m west inferred from 6000
    sq ft + photo proportion, storehouse/shed modelled in west remainder, NW bump not separately massed.
    Overture ML height 6.45m rejected (transom top alone documented 5.49m); parapet 9.9m by photo proportion.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87001237.py
model_file: models/montana/carbon/models-by-gers/6e782de1-3187-48d3-9a76-c9f0e43d7a1f.gltf
index: models/montana/carbon/index.yaml
anchor:
  lon: -108.91468757777778
  lat: 45.29594367777778
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000009000000296849368d3a5bc0dc700e8ddda546407b8505f7833a5bc0e275fd82dda546402887aaf3833a5bc07a0e76d4e2a546409bfeec478a3a5bc0210b2cdbe2a546403cdfaa468a3a5bc0266607a6e4a54640a65eb7088c3a5bc0e4a48ba8e4a54640067ef9098c3a5bc0df49b0dde2a54640a0c959338d3a5bc0740987dee2a54640296849368d3a5bc0dc700e8ddda54640
  bbox:
  - -108.9148689
  - 45.2958225
  - -108.9143037
  - 45.2960406
  index_anchor_offset_m: 9.05
---

# 87001237 — Glidden Mercantile

102 N. Main, Bridger, Carbon County, Montana.

Status **finished**. GERS `6e782de1-3187-48d3-9a76-c9f0e43d7a1f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001237.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- This two story, buff-colored brick commercial block is the finest example of commercial architecture in Bridger
- Red sandstone is used as a string course at the upper floor window sill level, for the first floor window sills, and as decorative banding on the corner piers of the front (east) facade
- Metal framed commercial glazing spans the front facade and wraps around the southeast corner
- An unusually wide band of leaded amethyst transom glass remains in place above, the commercial windows. The top of the transom glass is approximately 18' above the sidewalk
- The central main entrance is recessed on the east facade
- The cornice is finished with decorative corbelling, an attached decorative metal gutter, and buff-brick coping

## Footprint mismatch

MAJOR: Microsoft ML footprint 44.3x24.1m merges main block + rear warehouse/storehouse + neighbours. East edge (17.9m) taken as true front width; main depth 27.9m west inferred from 6000 sq ft + photo proportion, storehouse/shed modelled in west remainder, NW bump not separately massed. Overture ML height 6.45m rejected (transom top alone documented 5.49m); parapet 9.9m by photo proportion.

## Gaps

- Main-block depth inferred, not documented; west remainder allocation approximate
- Sign lettering not modelled (sign band geometry only, no photo texture)
- Red sandstone rendered in roof-material tone (4-material glTF writer); flat roof therefore reddish in aerial views
- Interior balcony/warehouse phases not distinguishable in photos

## Judge / review summary

_No judge/review summary recorded in index.yaml._
