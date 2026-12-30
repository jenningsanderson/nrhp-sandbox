---
nrhp_ref: '99000948'
nrhp_refs_all:
- '79002149'
- '99000948'
name: Liberty Theater
state: oregon
county: Union
county_slug: union
city: Lagrande
address: 1008 and 1010 Adams Ave.
gers_id: 365d3fd2-6753-4192-82cd-a865123ce190
status: finished
publishable: true
held_reason: null
lon: -118.09579603333333
lat: 45.32909865
eave_height_m: 8.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000948.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000948.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000948
  review: pipeline/manual-review/99000948-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: footprint-oversize-merged
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: **PUBLISHABLE** (held=false) | Verdict: **PUBLISHABLE** (held=false)
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/99000948.py
model_file: models/oregon/union/models-by-gers/365d3fd2-6753-4192-82cd-a865123ce190.gltf
index: models/oregon/union/index.yaml
anchor:
  lon: -118.09579603333333
  lat: 45.32909865
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000060000003ee0cb8e1e865dc01ee626c522aa4640558f8f7120865dc076f7a52325aa46407c2aa73d25865dc00f5fcbd01daa4640fa23b14923865dc0ce61084a1baa4640f4c29d0b23865dc09934a1a41baa46403ee0cb8e1e865dc01ee626c522aa4640
  bbox:
  - -118.096023
  - 45.3289578
  - -118.0956151
  - 45.3292584
  index_anchor_offset_m: 2.11
---

# 99000948 — Liberty Theater

1008 and 1010 Adams Ave., Lagrande, Union County, Oregon.

Status **finished**. GERS `365d3fd2-6753-4192-82cd-a865123ce190`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/99000948.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-oversize-merged

## Gaps

- Diamond brickwork approximated with applied buff diamonds; star transom muntins, ghost sign, interior not modelled; main roof form behind parapet inferred flat
- Render1: azimuth hid NW front behind fly tower/side wall - render2 from north (front+diamond band+side); centroid-fan roof replaced with rotated slab
- Independent review: Arched center windows still read mostly rectangular with trim caps; star transoms/ghost sign omitted. Packet nrhp block still carries stale ref 79002149/U.S. Post Office name from prior packet - queue/model ref is 99000948 Liberty Theater, address/name/footprint agree; flag for packet cleanup, not a siting hold.

## Judge / review summary

Review verdicts: Verdict: **PUBLISHABLE** (held=false) | Verdict: **PUBLISHABLE** (held=false) independentReview: recorded (separate agent)
