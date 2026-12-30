---
nrhp_ref: '94000900'
nrhp_refs_all:
- '94000900'
name: Leibig House
state: montana
county: Flathead
county_slug: flathead
city: Kalispell
address: 396 Fourth Ave. E. N.
gers_id: 5d85e609-3bef-4848-b545-55d22bf79faa
status: finished
publishable: true
held_reason: null
lon: -114.31007480000001
lat: 48.2048652
eave_height_m: 5.38
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000900.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000900.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000900
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: 'Moderate: OSM footprint is a plain 16.6x10.1m rectangle including wrap porch; complex
    Queen Anne plan (canted corners, rear wing) is interpreted inside it, main walls inset east/south
    for porch. Canted bays protrude slightly at corners. No evidence footprint merges a neighbor.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/94000900.py
model_file: models/montana/flathead/models-by-gers/5d85e609-3bef-4848-b545-55d22bf79faa.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.31007480000001
  lat: 48.2048652
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000050000005caad216d7935cc0ac36ffaf3a1a484043e6caa0da935cc0ef59d768391a4840b4739a05da935cc04fcaa486361a4840b6f5d37fd6935cc00da7cccd371a48405caad216d7935cc0ac36ffaf3a1a4840
  bbox:
  - -114.310219
  - 48.204789
  - -114.309967
  - 48.204916
  index_anchor_offset_m: 1.94
---

# 94000900 — Leibig House

396 Fourth Ave. E. N., Kalispell, Flathead County, Montana.

Status **finished**. GERS `5d85e609-3bef-4848-b545-55d22bf79faa`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000900.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-story Queen Anne-style Liebig House
- Queen Anne features include the complex plan, the wrap-around porch, the decorative wood shinglework in the gable ends, the leadedglass windows, the scrollwork, the canted corners, and the turned porch supports
- small hipped-roof dormers on the north and east sides
- house roof is hipped and gabled
- exterior walls sheathed in clapboard, and a random rubble basement

## Footprint mismatch

Moderate: OSM footprint is a plain 16.6x10.1m rectangle including wrap porch; complex Queen Anne plan (canted corners, rear wing) is interpreted inside it, main walls inset east/south for porch. Canted bays protrude slightly at corners. No evidence footprint merges a neighbor.

## Gaps

- Roof valley geometry between main gable/hip and front cross-gable simplified
- Leaded glass and scrollwork indicated only by trim/discs, not detailed
- Colors from B/W photos (light clapboard, dark shutters/roof)
- Heights by photo proportion; Overture ML 5.38m / manifest total 7.71m rejected too low
- Manifest spells name 'Leibig'; nomination text/photos spell 'Liebig' — model uses nomination spelling

## Judge / review summary

_No judge/review summary recorded in index.yaml._
