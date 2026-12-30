---
nrhp_ref: '12000593'
nrhp_refs_all:
- '12000593'
name: Coram Hotel, The
state: montana
county: Lincoln
county_slug: lincoln
city: Libby
address: 302 California Ave.
gers_id: b4ad8b1a-1ab3-4cd3-baf8-e9956e58ecba
status: finished
publishable: true
held_reason: null
lon: -115.55271727142858
lat: 48.3932761
eave_height_m: 8.41
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12000593.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12000593.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12000593
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: 'Footprint L (east leg 14.3x24.3m, north leg 37.4x13.7m) matches the text bay counts
    (6 east / 9 north) and was used as the original building; the two west additions described in Section
    7 are outside or merged into this footprint and are not separately modeled, and the noncontributing
    2000 garage SW is excluded. Heights: Overture ML 8.41m treated as low for 3 hotel floors; eave 10.0m/ridge
    13.2m…'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/12000593.py
model_file: models/montana/lincoln/models-by-gers/b4ad8b1a-1ab3-4cd3-baf8-e9956e58ecba.gltf
index: models/montana/lincoln/index.yaml
anchor:
  lon: -115.55271727142858
  lat: 48.3932761
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000070000000a5f043260e35cc08e23d6e25332484006aba0585de35cc01250e10852324840311c19f55ae35cc0bb95ca805832484098e2056c62e35cc0ee68d25c5d3248408b76cbc463e35cc0d87a2bb759324840296442275fe35cc0b63aefb5563248400a5f043260e35cc08e23d6e253324840
  bbox:
  - -115.5529644
  - 48.3931285
  - -115.5524266
  - 48.3934742
  index_anchor_offset_m: 8.53
---

# 12000593 — Coram Hotel, The

302 California Ave., Libby, Lincoln County, Montana.

Status **finished**. GERS `b4ad8b1a-1ab3-4cd3-baf8-e9956e58ecba`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/12000593.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- The three story L-shaped building with two small northern additions
- main facade fronts California Avenue to the east, the facade facing Third Street to the north
- topped by a cross-hipped roof protected with wood and asphalt shingles
- three centered dormers; a barrel-vaulted dormer flanked by hipped dormers
- The east elevation contains six rectangular one-over-one double-hung windows displaying wood framing in both the third and second floors
- nine rectangular one-over-one double-hung windows in the third story and nine rectangular window openings covered with plywood

## Footprint mismatch

Footprint L (east leg 14.3x24.3m, north leg 37.4x13.7m) matches the text bay counts (6 east / 9 north) and was used as the original building; the two west additions described in Section 7 are outside or merged into this footprint and are not separately modeled, and the noncontributing 2000 garage SW is excluded. Heights: Overture ML 8.41m treated as low for 3 hotel floors; eave 10.0m/ridge 13.2m estimated from story count (no photos).

## Gaps

- TEXT ONLY: Photos PDF is an NPS 'Not Authorized' placeholder (fetched 2026-12-17); no nomination photos exist in cache, so colors, sign lettering and exact proportions are unverified
- West 2-story + 1-story additions not modeled (outside/merged in footprint); noncontributing garage excluded
- Neon Libby Hotel signs modeled as plain panels without lettering
- Ground-floor east bay divisions approximate the enclosed original 6 bays described in text

## Judge / review summary

_No judge/review summary recorded in index.yaml._
