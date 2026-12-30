---
nrhp_ref: '01000116'
nrhp_refs_all:
- '01000116'
name: Harrison Lake Patrol Cabin
state: montana
county: Flathead
county_slug: flathead
city: Glacier National Park
address: US 2
gers_id: dadd18da-f37f-4792-8d0e-34e6b80a20ba
status: finished
publishable: true
held_reason: null
lon: -113.7559164
lat: 48.5272326
eave_height_m: 5.0
total_height_m: 4.75
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000116.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000116.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000116
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: 'MAJOR: Overture/OSM footprint 10.0x14.2m (~142m2) vs nomination site-map 14x26ft
    = 4.3x7.9m (~34m2), ~2.3x linear oversize. Evidence-size cabin sculpted centered on footprint centroid,
    long axis N-S with porch south; most of polygon left empty. Do not scale model to polygon.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/01000116.py
model_file: models/montana/flathead/models-by-gers/dadd18da-f37f-4792-8d0e-34e6b80a20ba.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -113.75590362
  lat: 48.52724574
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000cf4653e25f705cc0ad1ee6817e4348409e8bd01962705cc07e6c37667e434840455a74fc61705cc07a0327367a4348407615f7c45f705cc015f6fe507a434840cf4653e25f705cc0ad1ee6817e434840
  bbox:
  - -113.7559876
  - 48.5271671
  - -113.7558453
  - 48.5272982
  index_anchor_offset_m: 1.73
---

# 01000116 — Harrison Lake Patrol Cabin

US 2, Glacier National Park, Flathead County, Montana.

Status **finished**. GERS `dadd18da-f37f-4792-8d0e-34e6b80a20ba`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/01000116.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- cabin is a single-level structure constructed of square-notched logs with pole chinking
- log-framed gable roof is surfaced with wood shingles
- roofline extends forward to shelter a large front porch running the width of the structure
- entry door is composed of vertical wood members without fenestration
- Two small wood-framed windows are also present
- exterior has a dark brown finish

## Footprint mismatch

MAJOR: Overture/OSM footprint 10.0x14.2m (~142m2) vs nomination site-map 14x26ft = 4.3x7.9m (~34m2), ~2.3x linear oversize. Evidence-size cabin sculpted centered on footprint centroid, long axis N-S with porch south; most of polygon left empty. Do not scale model to polygon.

## Gaps

- Second window location (south wall under porch) inferred; east window confirmed photo p.3, text says two total.
- Door placed in west wall near south corner per photo p.1; interior photos pp.5,7,9 consistent but not conclusive.
- Heights by photo proportion eave 2.55m ridge 4.25m; manifest area-default eave 5.0m/total 8.74m rejected.
- Outhouse and hitchrack on site are not part of listing; not modeled.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
