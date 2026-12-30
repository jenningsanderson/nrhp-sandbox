---
nrhp_ref: '15000779'
nrhp_refs_all:
- '15000779'
name: Washington High School
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1300 SE. Stark St.
gers_id: fbfbdd27-8848-45f3-89fa-9f08f543cb5b
status: finished
publishable: true
held_reason: null
lon: -122.65222991176472
lat: 45.51897124705882
eave_height_m: 15.45
total_height_m: 17.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000779.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000779.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000779
  review: pipeline/manual-review/15000779-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: **PUBLISHABLE | Verdict: **PUBLISHABLE preserved independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/15000779.py
model_file: models/oregon/multnomah/models-by-gers/fbfbdd27-8848-45f3-89fa-9f08f543cb5b.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.65222991176472
  lat: 45.51897124705882
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000110000000e260f55c2a95ec020819ab56fc24640cc649357c2a95ec0f36aca5f6bc246400264e8d8c1a95ec0f36aca5f6bc24640f64201dbc1a95ec0c53a55be67c24640debb17a9c1a95ec0c53a55be67c246403edb59aac1a95ec0ea78cc4065c24640c0232a54b7a95ec09d7f603365c2464096a47c52b7a95ec02471a0d167c246409648580ab7a95ec02471a0d167c2464025ec3603b7a95ec06ccaba2473c246409ca96b48b7a95ec0018a912573c24640732abe46b7a95ec0a6f0a0d975c24640021fcda2c1a95ec0f3e90ce775c246402c9e7aa4c1a95ec0adb9484673c246402ce395dac1a95ec0adb9484673c2464020c2aedcc1a95ec020819ab56fc246400e260f55c2a95ec020819ab56fc24640
  bbox:
  - -122.6524867
  - 45.5187134
  - -122.6517952
  - 45.5192231
  index_anchor_offset_m: 6.93
---

# 15000779 — Washington High School

1300 SE. Stark St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `fbfbdd27-8848-45f3-89fa-9f08f543cb5b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/15000779.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Quote/relief panels simplified to terracotta plaques; ganged-window grouping approximated by even bays
- Roof terrace/HVAC/skylights not modelled; overruns simplified

## Judge / review summary

Review verdicts: Verdict: **PUBLISHABLE | Verdict: **PUBLISHABLE preserved independentReview: recorded (separate agent)
