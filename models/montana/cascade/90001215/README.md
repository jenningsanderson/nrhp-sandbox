---
nrhp_ref: '90001215'
nrhp_refs_all:
- '90001215'
name: Ford, Lee M., House
state: montana
county: Cascade
county_slug: cascade
city: Great Falls
address: 401 4th Ave. N.
gers_id: 7846f20d-a408-4203-afab-6c702dfd45dd
status: finished
publishable: true
held_reason: null
lon: -111.30042314545454
lat: 47.510000781818185
eave_height_m: 6.78
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001215.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001215.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001215
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/90001215.py
model_file: models/montana/cascade/models-by-gers/7846f20d-a408-4203-afab-6c702dfd45dd.gltf
index: models/montana/cascade/index.yaml
anchor:
  lon: -111.30042314545454
  lat: 47.510000781818185
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000b0000000b39002c3cd35bc05aa3795b44c14740b4a382d437d35bc0b9abb24a44c14740fb69edc737d35bc0b11e526749c14740c60e74fe37d35bc0b11e526749c14740c60e74fe37d35bc06ffb79ae4ac14740d62b76453ad35bc03f77ddb64ac14740bee9a7493ad35bc0e0a2ee5e49c14740829dac623bd35bc0b11e526749c147405319106b3bd35bc0d09f916346c14740237bce273cd35bc0d09f916346c147400b39002c3cd35bc05aa3795b44c14740
  bbox:
  - -111.3005476
  - 47.5098966
  - -111.3002796
  - 47.5100926
  index_anchor_offset_m: 2.52
---

# 90001215 — Ford, Lee M., House

401 4th Ave. N., Great Falls, Cascade County, Montana.

Status **finished**. GERS `7846f20d-a408-4203-afab-6c702dfd45dd`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90001215.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- massive, two-and-one-half-story dignified stone residence, set on a high foundation, and featuring a pyramidal hip roof with wide eaves, and deep wrap-around porch
- foundation and walls are constructed of solid, carefully squared, pinkish-grey sandstone
- walls above the second floor windows are topped with a wide wooden frieze, above which sawn wood corbels support a wide, overhanging eaves
- Matching hipped roof dormers with similar, scaled-down eave treatment project from the main roof
- southern bay features a gable roof with stucco infill and mock half-timber framing on the gable end
- tall stone chimney rises on the west elevation

## Gaps

- South porch strip and east porte-cochere built proud of OSM footprint (open structures, photo pp.1,9); porch concave flare approximated by sloped slabs, balcony deck simplified.
- North wing/recess fenestration unseen in photos, singly placed inference; dormer positions S/W/E from photos, N from text maid's room.
- Garage (1909, photo p.7) and pigeon house are separate resources, not modeled in this footprint.
- Heights: eave 7.1m vs Overture ML 6.78m, peak/chimney by photo ratio, no dimension in text.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
