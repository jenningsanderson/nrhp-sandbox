---
nrhp_ref: '83001066'
nrhp_refs_all:
- '83001066'
name: Ketterer, Emil, House
state: montana
county: Gallatin
county_slug: gallatin
city: Bozeman
address: 35 N. Grand Ave.
gers_id: 362855c2-af1a-4924-8817-c06fd9371d3f
status: finished
publishable: true
held_reason: null
lon: -111.04029141999999
lat: 45.679995
eave_height_m: 5.0
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001066.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001066.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001066
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: 'MAJOR: Overture/OSM polygon 13.8x34.4m is over twice the house N-S extent - merged
    with neighbouring Ketterer commercial building north along Grand Ave. House sculpted ~14x13m in southern
    portion; northern footprint left empty. Placement inferred, not surveyed.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/83001066.py
model_file: models/montana/gallatin/models-by-gers/362855c2-af1a-4924-8817-c06fd9371d3f.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.04029141999999
  lat: 45.679995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/tierc-t2/phase1b.json
  footprint_wkb_hex: 01030000000100000005000000075f984c95c25bc003bffc0406d74640a38bf27192c25bc0c70270fd05d74640f772446392c25bc069ef422910d746405a46ea3d95c25bc0a4abcf3010d74640075f984c95c25bc003bffc0406d74640
  bbox:
  - -111.0403625
  - 45.6798703
  - -111.0401848
  - 45.6801816
  index_anchor_offset_m: 3.7
---

# 83001066 — Ketterer, Emil, House

35 N. Grand Ave., Bozeman, Gallatin County, Montana.

Status **finished**. GERS `362855c2-af1a-4924-8817-c06fd9371d3f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/83001066.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two storey, wood framed walls are veneered with brick laid in American Bond
- roof is hipped with a gabled protrusion to the east
- oculus is centered in the east gable end
- three gable-ended dormers
- open porch, supported by Doric columns, wraps around the southeast corner
- small, open-railed, second storey balcony mark the main entrance

## Footprint mismatch

MAJOR: Overture/OSM polygon 13.8x34.4m is over twice the house N-S extent - merged with neighbouring Ketterer commercial building north along Grand Ave. House sculpted ~14x13m in southern portion; northern footprint left empty. Placement inferred, not surveyed.

## Gaps

- MAJOR footprint mismatch (see below); house position within merged polygon inferred from address (35 N Grand, just north of Main) - southern portion.
- Eave 7.0/ridge 10.0/chimney 10.6m by photo proportion; manifest area-default 5.0/8.2m rejected as too low for 2.5 storeys.
- North projection (text) not separately massed; north/west window counts inferred regular per text. Chimneys from photo contradict no-fireplace text - photo followed, labeled.
- Outbuilding + access ramp at south property line (text) not modeled (not the listed house).

## Judge / review summary

_No judge/review summary recorded in index.yaml._
