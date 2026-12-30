---
nrhp_ref: '74001099'
nrhp_refs_all:
- '74001099'
name: Alta Ranger Station
state: montana
county: Ravalli
county_slug: ravalli
city: Conner
address: S of Conner in Bitterroot National Forest
gers_id: f875e5c3-948b-44b1-b458-60fba503b134
status: finished
publishable: true
held_reason: null
lon: -114.29958856
lat: 45.6188732
eave_height_m: null
total_height_m: null
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001099.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001099.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001099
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
source_script: pipeline/manual/74001099.py
model_file: models/montana/ravalli/models-by-gers/f875e5c3-948b-44b1-b458-60fba503b134.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.29958856
  lat: 45.6188732
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000b4e55c8a2b935cc06d6d86c036cf4640b4f9c9622c935cc0540bdb0539cf4640428067d62d935cc08a52e7f637cf4640780c8ffd2c935cc0a3b492b135cf4640b4e55c8a2b935cc06d6d86c036cf4640
  bbox:
  - -114.2996727
  - 45.6188261
  - -114.2995325
  - 45.6189277
  index_anchor_offset_m: 6.91
---

# 74001099 — Alta Ranger Station

S of Conner in Bitterroot National Forest, Conner, Ravalli County, Montana.

Status **finished**. GERS `f875e5c3-948b-44b1-b458-60fba503b134`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/74001099.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

True

## Gaps

- FOOTPRINT MISMATCH: polygon 67m2 vs nomination 14x16ft cabin (21m2), ~3x area
- saddle-notch corners / mud chinking not modeled, color only
- small frame toilet on site not modeled

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**74001099 manual model review**

Photo 1966 looking SE vs render az120: low log cabin, low-pitch board gable, plank door flanked by four-pane windows, stone foundation. Iter2 raised eave/lowered ridge to photo proportions. GAP: FOOTPRINT MISMATCH 67m2 vs 14x16ft (21m2).

Iterations: 3 (render1 -> render2, viewed vs nomination photos each time). Note: bowtie/hourglass window artifacts in PNG renders are the shared renderer's painter depth-sort on large wall triangles; glTF opening geometry is planar quads offset from wall.

### Independent review (2026-12-24, not sculptor) — verdict: FIXED

Read nomination text cache (`conflation/batch2/cache/74001099-Text.pdf`), viewed nomination photos via pdftoppm, viewed render2, script and metadata; compared footprint/roof/stories/bays/features/material; fixed largest discrepancies in `pipeline/manual/74001099.py`, reran, viewed render3 (render3), iterated once more where render3 showed a defect.

Footprint: Honest oversize, not clearly wrong building: NRHP point inside polygon (0m), rotated 8.7x7.8m/67m2 vs nomination 14x16ft/21m2 (~3x area, ~1.8x linear) - ML footprint inflated around isolated cabin. Model will read oversized on map; flag must stay.

Fixes: north facade corrected to plank door + one four-pane window (was door flanked by pair; text/photo: one window per south/north/west); eave/ridge 2.7/3.6->2.45/3.85m for cabin pitch/proportions; lighter weathered log/board roof colors.

Remaining: footprint ~3x nomination area; saddle-notch/chinking color only; frame toilet unmodeled.

Metadata: `independentReview` in models/montana/by-gers/f875e5c3-948b-44b1-b458-60fba503b134/metadata.json (held=false); model 11067 bytes, 40 triangles. Bowtie/painter artifacts in PNG are renderer depth-sort, not glTF geometry.
