---
nrhp_ref: '83001061'
nrhp_refs_all:
- '83001061'
name: Hornet Lookout
state: montana
county: Flathead
county_slug: flathead
city: Flathead National Forest
address: Hornet Mountain
gers_id: 93283ba1-a4b4-445a-afd1-2f0db2948b09
status: finished
publishable: true
held_reason: null
lon: -114.51302667999998
lat: 48.879662960000005
eave_height_m: 3.0
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001061.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001061.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001061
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
  footprint_mismatch: Overture/OSM polygon is 6.1x5.2m vs nominated 14x14ft (4.27m) square; polygon evidently
    includes eaves/shadow margin. Model is the evidence 4.27m square centred on footprint centroid, ridge
    E-W; do not scale to polygon.
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/83001061.py
model_file: models/montana/flathead/models-by-gers/93283ba1-a4b4-445a-afd1-2f0db2948b09.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.51302667999998
  lat: 48.879662960000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000005000000e67fa8ead4a05cc00bb19f6a997048403317b83cd6a05cc0ff78af5a99704840391ca732d6a05cc00cb7d7dd97704840ec8497e0d4a05cc0832ff1ec97704840e67fa8ead4a05cc00bb19f6a99704840
  bbox:
  - -114.513076
  - 48.8796346
  - -114.512993
  - 48.8796819
  index_anchor_offset_m: 0.78
---

# 83001061 — Hornet Lookout

Hornet Mountain, Flathead National Forest, Flathead County, Montana.

Status **finished**. GERS `93283ba1-a4b4-445a-afd1-2f0db2948b09`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/83001061.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- 14' x 14' single room log cabin with a roof-mounted 6' x 6' cupola
- resting on a native rock foundation
- made of 8-10 inch logs which are saddle-notched at the corners
- Gable ends of the cabin and the cupola are framed with rough sawn lumber and covered with shingles
- large windows on all sides with heavy wooden shutters
- A single door is located on the east elevation

## Footprint mismatch

Overture/OSM polygon is 6.1x5.2m vs nominated 14x14ft (4.27m) square; polygon evidently includes eaves/shadow margin. Model is the evidence 4.27m square centred on footprint centroid, ridge E-W; do not scale to polygon.

## Gaps

- Heights by photo proportion (no NRHP dimension beyond plan); eave 2.7m total 6.0m estimated
- Shutter open/closed state varies by photo; modeled closed on gable/cupola, partly open on side window banks
- Caption directions pp.4/10 appear inconsistent with door-on-east text; text governed
- Rock-letter sign, privy remnants and clearcut site features not modeled (building only)

## Judge / review summary

_No judge/review summary recorded in index.yaml._
