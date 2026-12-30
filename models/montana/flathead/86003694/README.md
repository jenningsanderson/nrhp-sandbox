---
nrhp_ref: '86003694'
nrhp_refs_all:
- '86003694'
name: Swiftcurrent Fire Lookout
state: montana
county: Flathead
county_slug: flathead
city: West Glacier
address: Near the Continental Garden Wall in vicinity of Swiftcurrent Mountain
gers_id: f555ad2a-136e-42c1-b0c4-f555b8c33b7d
status: finished
publishable: true
held_reason: null
lon: -113.76698489999998
lat: 48.785589
eave_height_m: 3.0
total_height_m: 6.72
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003694.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003694.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003694
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Minor: Overture square side 4.92m vs 14ft (4.27m) cab; used as battered stone-base
    outline, cab inset to text dimension. Guy-wire anchors lie outside polygon, as photographed.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86003694.py
model_file: models/montana/flathead/models-by-gers/f555ad2a-136e-42c1-b0c4-f555b8c33b7d.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -113.76698489999998
  lat: 48.785589
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000050000003cb4d9a216715cc0a5f622da8e6448405f5caad216715cc06a6ee0698d644840e38519bf15715cc0f9cca32c8d6448408a3db48f15715cc09f950f9c8e6448403cb4d9a216715cc0a5f622da8e644840
  bbox:
  - -113.767018
  - 48.7855583
  - -113.766941
  - 48.7856095
  index_anchor_offset_m: 0.7
---

# 86003694 — Swiftcurrent Fire Lookout

Near the Continental Garden Wall in vicinity of Swiftcurrent Mountain, West Glacier, Flathead County, Montana.

Status **finished**. GERS `f555ad2a-136e-42c1-b0c4-f555b8c33b7d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86003694.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-story, 14x14, square plan structure
- first floor is constructed of coursed ashlar stone, gathered locally
- gable roof has heavy timber framing, with a flagstone and mortar roof surface
- large multi-light awning windows dominated all four elevations
- pairs of large two-light windows dominate the interior of this small building
- basement storage area

## Footprint mismatch

Minor: Overture square side 4.92m vs 14ft (4.27m) cab; used as battered stone-base outline, cab inset to text dimension. Guy-wire anchors lie outside polygon, as photographed.

## Gaps

- Photos show shutters closed; model shows glazing with shutters folded flat (in-use inference)
- Door face not captioned; placed SE with stone steps per photo p.3; basement door face inferred
- Guy-wire anchor positions approximate from photos
- Manifest height 3.0/4.2m area-default rejected; text 10-ft tower + cab + roof used

## Judge / review summary

_No judge/review summary recorded in index.yaml._
