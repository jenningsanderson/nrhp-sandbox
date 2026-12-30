---
nrhp_ref: '83003978'
nrhp_refs_all:
- '83003978'
name: Hotel Metlen
state: montana
county: Beaverhead
county_slug: beaverhead
city: Dillon
address: 5 S. Railroad Ave.
gers_id: ac1a2700-0c70-4d14-895a-52cfe14fa4d7
status: finished
publishable: true
held_reason: null
lon: -112.63885239999999
lat: 45.217907600000004
eave_height_m: 5.0
total_height_m: 16.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003978.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003978.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003978
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/83003978.py
model_file: models/montana/beaverhead/models-by-gers/ac1a2700-0c70-4d14-895a-52cfe14fa4d7.gltf
index: models/montana/beaverhead/index.yaml
anchor:
  lon: -112.63885239999999
  lat: 45.217907600000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000500000016d9733ee1285cc07f83f6eae39b464026c5c727e4285cc05a87fe64e79b4640c0554387e5285cc0b4aa251de59b4640b069ef9de2285cc0daa61da3e19b464016d9733ee1285cc07f83f6eae39b4640
  bbox:
  - -112.6390093
  - 45.2178234
  - -112.6387478
  - 45.2179991
  index_anchor_offset_m: 2.09
---

# 83003978 — Hotel Metlen

5 S. Railroad Ave., Dillon, Beaverhead County, Montana.

Status **finished**. GERS `ac1a2700-0c70-4d14-895a-52cfe14fa4d7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/83003978.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- mansard roof with projecting dormers
- central tower, projecting a story-and-one-half above the cresting line
- two stories in height, with an additional story tucked under the gentle concave curve of the mansard roof
- street facade is organized in balanced units symmetrical around the central tower
- divided into five bays
- low, random-coursed, rusticated, ashlar foundation

## Gaps

- FOOTPRINT MISMATCH: Overture/OSM rectangle 18.2x10.1m (SE edge 10.1m) cannot hold 5-bay front + long NE side; sculpted ~18x30m evidence scale centred on centroid, front axis 49.5deg from footprint. Coordinator rematch/review before merge.
- Heights photo-ratio (no Overture height): cornice 8.6, mansard crest 11.2, tower cap 14.2, flagpole 16.6.
- Sign/canopy lettering omitted (panels/blocks only); neon tubes, penthouse, SW/rear fenestration inferred.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
