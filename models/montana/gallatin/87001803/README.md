---
nrhp_ref: '87001803'
nrhp_refs_all:
- '87001803'
name: First Baptist Church
state: montana
county: Gallatin
county_slug: gallatin
city: Bozeman
address: 120 S. Grand
gers_id: e4d27f99-e4a0-467f-9714-6084cf4f6e37
status: finished
publishable: true
held_reason: null
lon: -111.03978016
lat: 45.67746522
eave_height_m: 7.56
total_height_m: 12.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001803.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001803.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001803
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87001803.py
model_file: models/montana/gallatin/models-by-gers/e4d27f99-e4a0-467f-9714-6084cf4f6e37.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.03978016
  lat: 45.67746522
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t2/phase1b.json
  footprint_wkb_hex: 010300000001000000050000002349b5f48dc25bc09d6a8885b5d64640c00bb66c88c25bc0a39d899fb5d64640f0a65b7688c25bc01219b1aab9d646408884effd8dc25bc0a1a58691b9d646402349b5f48dc25bc09d6a8885b5d64640
  bbox:
  - -111.0399165
  - 45.6774146
  - -111.0395767
  - 45.6775411
  index_anchor_offset_m: 2.96
---

# 87001803 — First Baptist Church

120 S. Grand, Bozeman, Gallatin County, Montana.

Status **finished**. GERS `e4d27f99-e4a0-467f-9714-6084cf4f6e37`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001803.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- rectangular plan with a projecting square tower at the entry with crenelated parapet
- one-bay facade is asymmetrical and consists of one-over-one double-hung windows at the daylight basement level
- enormous Gothic arched stained glass window in the center that has heavy wooden tracery in a Gothic and lancet arch pattern
- Fixed, rectangular, stained glass windows with brick buttresses between each set of three windows run down the southern and northern elevators
- second, double wooden door entrance on the west facade with a Gothic arch transom
- brick construction is of a running bond pattern

## Gaps

- FOOTPRINT MISMATCH: Overture/OSM plain 26.3x13.7m rectangle has no tower projection; SW tower sculpted proud of west and south walls by 0.4m, nave rooted in rectangle.
- Heights by photo proportion: eave 6.8m, ridge 11.2m, tower crenellations 12.1m; Overture ML 7.56m taken as approx. eave, generic total 14.17m rejected.
- Single exterior photo (p.1, looking NE): north elevation mirrored from south per text, east gable window inferred, dormer side/position (south slope near east) inferred.
- Stained-glass colors and heavy wooden tracery simplified to accent/trim geometry; brick color from B/W tone + running-bond text.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
