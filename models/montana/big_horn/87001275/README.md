---
nrhp_ref: '87001275'
nrhp_refs_all:
- '87001275'
name: Lodge Grass Merchandise Company Store
state: montana
county: Big Horn
county_slug: big_horn
city: Lodge Grass
address: First Ave.
gers_id: fdb5700f-8646-40e1-817b-fe4f3d5601fb
status: finished
publishable: true
held_reason: null
lon: -107.3655085
lat: 45.3153616
eave_height_m: 6.63
total_height_m: 6.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001275.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001275.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001275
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
  footprint_mismatch: Rear cinder-block shed addition is NOT in the 10.35x8.6m footprint polygon; modeled
    as evidence form projecting north of footprint (flagged). Awning/porch projects south as in photos.
    South facade = long south edge per text compass + front width:height in p.3.
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87001275.py
model_file: models/montana/big_horn/models-by-gers/fdb5700f-8646-40e1-817b-fe4f3d5601fb.gltf
index: models/montana/big_horn/index.yaml
anchor:
  lon: -107.3654992
  lat: 45.31537162
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000c71b4fba63d75ac00b62a06b5fa8464084f5dac765d75ac0d091a68b5ea84640b4d8374165d75ac0d788601c5ca84640c15e173463d75ac0a71831fd5ca84640c71b4fba63d75ac00b62a06b5fa84640
  bbox:
  - -107.3655872
  - 45.315311
  - -107.3654299
  - 45.315412
  index_anchor_offset_m: 1.33
---

# 87001275 — Lodge Grass Merchandise Company Store

First Ave., Lodge Grass, Big Horn County, Montana.

Status **finished**. GERS `fdb5700f-8646-40e1-817b-fe4f3d5601fb`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001275.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- rectangular brick commercial structure
- Has a flat roof and parapet walls
- south facade is a recessed doorway in the center, with large single pane windows on either side
- wood frame, tin covered awning extends in front of the south entry
- two long, narrow small square multipane skylight windows
- east elevation has two arched windows and one display window, which are boarded up

## Footprint mismatch

Rear cinder-block shed addition is NOT in the 10.35x8.6m footprint polygon; modeled as evidence form projecting north of footprint (flagged). Awning/porch projects south as in photos. South facade = long south edge per text compass + front width:height in p.3.

## Gaps

- Sign lettering omitted: blank signboard
- Brick color from B&W photos + text only (medium red-brown assumed)
- West/rear fenestration partly inferred
- Mesh over display windows suggested by horizontal strips

## Judge / review summary

_No judge/review summary recorded in index.yaml._
