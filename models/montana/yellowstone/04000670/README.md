---
nrhp_ref: '04000670'
nrhp_refs_all:
- '04000670'
name: Armour Cold Storage
state: montana
county: Yellowstone
county_slug: yellowstone
city: Billings
address: 1 S. Broadway
gers_id: fe66489a-c413-4e9c-9057-c35f1ff566f8
status: finished
publishable: true
held_reason: null
lon: -108.50399382
lat: 45.78072176
eave_height_m: null
total_height_m: null
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000670.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000670.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000670
  review: pipeline/manual-review/04000670-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-threshold
  provisional: true
  footprint_mismatch: 'True'
  gaps_count: 3
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/04000670.py
model_file: models/montana/yellowstone/models-by-gers/fe66489a-c413-4e9c-9057-c35f1ff566f8.gltf
index: models/montana/yellowstone/index.yaml
anchor:
  lon: -108.50399382
  lat: 45.78072176
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000b071fdbb3e205bc086ab0320eee34640bbfc3d6741205bc042be3a7df3e3464059130b7c45205bc01a379089efe3464019e835d142205bc0f3e32f2deae34640b071fdbb3e205bc086ab0320eee34640
  bbox:
  - -108.504241
  - 45.780584
  - -108.503829
  - 45.7808682
  index_anchor_offset_m: 16.21
---

# 04000670 — Armour Cold Storage

1 S. Broadway, Billings, Yellowstone County, Montana.

Status **finished**. GERS `fe66489a-c413-4e9c-9057-c35f1ff566f8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/04000670.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

True

## Gaps

- footprint sides 22.1/23.5m vs nomination 64x80ft (19.5x24.4m): long side matches, short side ~2.6m wide
- corbelling simplified to trim band
- loading-dock brackets not modeled

## Judge / review summary

independentReview: recorded (separate agent)
