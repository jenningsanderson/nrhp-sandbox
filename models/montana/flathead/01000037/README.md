---
nrhp_ref: '01000037'
nrhp_refs_all:
- '01000037'
name: Lincoln Creek Snowshoe Cabin
state: montana
county: Flathead
county_slug: flathead
city: Glacier National Park, W. Glacier
address: US 2
gers_id: 2aa3952c-e078-4341-a111-5dbb3509f091
status: finished
publishable: true
held_reason: null
lon: -113.88111792
lat: 48.49784674
eave_height_m: 3.0
total_height_m: 4.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000037.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000037.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000037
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
  footprint_mismatch: Footprint 6.7x4.2m long axis WNW-ESE fits cabin+west porch orientation in photos,
    but is too short for cabin plus full 10ft porch extension; porch compressed inside polygon (see gaps).
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/01000037.py
model_file: models/montana/flathead/models-by-gers/2aa3952c-e078-4341-a111-5dbb3509f091.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -113.88111792
  lat: 48.49784674
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000050000009752978c63785cc0959ba8a5b93f4840025f76f464785cc07107454eba3f48403d77274465785cc04e1df521b93f4840d36a48dc63785cc007712f7ab83f48409752978c63785cc0959ba8a5b93f4840
  bbox:
  - -113.8811808
  - 48.4978173
  - -113.881076
  - 48.4978731
  index_anchor_offset_m: 0.79
---

# 01000037 — Lincoln Creek Snowshoe Cabin

US 2, Glacier National Park, W. Glacier, Flathead County, Montana.

Status **finished**. GERS `2aa3952c-e078-4341-a111-5dbb3509f091`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/01000037.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- single-level building constructed of reverse saddle-notched logs with axe-cut ends
- Oakum chinking was placed between logs, and covered with wood poles
- log-framed gable roof is surfaced with wood shakes
- roofline extends 10 feet in front of the cabin, creating a large log-framed covered porch
- Sill logs rest on a series of stone piers. No foundation exists
- solid entry door is composed of vertical wood members without fenestration

## Footprint mismatch

Footprint 6.7x4.2m long axis WNW-ESE fits cabin+west porch orientation in photos, but is too short for cabin plus full 10ft porch extension; porch compressed inside polygon (see gaps).

## Gaps

- Low-confidence/provisional match: OSM footprint named Patrol Cabin, 6.7x4.2m; identity not independently verified
- Porch compressed to 2.6m to fit footprint vs text 10ft (3.05m) roof extension; cabin 4.1m within footprint
- Roof material conflict: text wood shakes / materials list metal / photos bright metal — modeled weathered light gray-brown
- Second window placement (south wall) inferred; east window confirmed by interior photo, text gives only count of two
- Log chinking poles simplified to dark chink bands between log courses

## Judge / review summary

_No judge/review summary recorded in index.yaml._
