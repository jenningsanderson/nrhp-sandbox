---
nrhp_ref: '100002774'
nrhp_refs_all:
- '100002774'
name: Cougar Peak Lookout
state: montana
county: Sanders
county_slug: sanders
city: Thompson Falls
address: Plains / Thompson Falls Ranger District, Lolo NF
gers_id: c197e784-6244-46ff-a91d-8092d13c3d87
status: finished
publishable: true
held_reason: null
lon: -115.3835268
lat: 47.7446548
eave_height_m: 3.0
total_height_m: 4.75
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100002774.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100002774.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100002774
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Oversized/elongated ML footprint 5.6x7.5 m vs 4.27x4.27 m cab (6.1 m square incl.
    3-ft catwalk): text dimensions sculpted centered in footprint frame, polygon long axis ~N-S retained
    for orientation only.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100002774.py
model_file: models/montana/sanders/models-by-gers/c197e784-6244-46ff-a91d-8092d13c3d87.gltf
index: models/montana/sanders/index.yaml
anchor:
  lon: -115.3835268
  lat: 47.7446548
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000500000018d2e1218cd85cc02ae09ee74fdf4740faec80eb8ad85cc06ccf2c0950df47403cdc0e0d8bd85cc0c4b2994352df4740417fa1478cd85cc083c30b2252df474018d2e1218cd85cc02ae09ee74fdf4740
  bbox:
  - -115.383562
  - 47.744626
  - -115.383479
  - 47.744698
  index_anchor_offset_m: 0.93
---

# 100002774 — Cougar Peak Lookout

Plains / Thompson Falls Ranger District, Lolo NF, Thompson Falls, Sanders County, Montana.

Status **finished**. GERS `c197e784-6244-46ff-a91d-8092d13c3d87`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100002774.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- 14 ft. by 14 ft. wood frame building with a pyramidal roof
- Unlike most L-4 lookouts, Cougar Peak lacks a tower
- built on foundation of locally sourced, mortared stone
- entry into the lookout house is located at the east end of the south wall
- Four, nine-light windows are located west of the door
- remaining three walls each contain a ribbon of five, four-light wood window sashes

## Footprint mismatch

Oversized/elongated ML footprint 5.6x7.5 m vs 4.27x4.27 m cab (6.1 m square incl. 3-ft catwalk): text dimensions sculpted centered in footprint frame, polygon long axis ~N-S retained for orientation only.

## Gaps

- Photos PDF NOT digitized: fetch 2026-12-17 returned HTTP 200 1965-byte 150x90 PNG placeholder (cached at .cache-nrhp-photos/100002774.pdf); sculpted from Section 7 text + photo captions only, no photo comparison possible
- Contributing outhouse (~100 ft NW), storage cellar, and noncontributing radio repeater shed are separate resources, not modeled
- Heights by L-4 proportions (eave 2.95 m, apex 4.55 m, pipe 4.75 m); manifest area-default 3.0/4.2 m
- Siding/roof colors inferred weathered wood/cedar; text gives no color
- Catwalk leg lengths assume flat talus at foundation base

## Judge / review summary

_No judge/review summary recorded in index.yaml._
