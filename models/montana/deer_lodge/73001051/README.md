---
nrhp_ref: '73001051'
nrhp_refs_all:
- '73001051'
name: Hearst Free Library
state: montana
county: Deer Lodge
county_slug: deer_lodge
city: Anaconda
address: Main and 4th Sts.
gers_id: f0ad56e4-13b9-4443-a8db-981ac54afbee
status: finished
publishable: true
held_reason: null
lon: -112.9534048
lat: 46.1269571
eave_height_m: 9.93
total_height_m: 10.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73001051.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73001051.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73001051
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: 'MINOR: Overture polygon 24.5x25.1m is ~2m larger in each dimension than text building
    72x75ft (21.9x22.9m), possibly including steps/portico/lawn edge. Sculpted text dimensions aligned
    to polygon rotation, front on north edge facing Fourth, east side to Main. Cornice/eave 9.93m Overture
    height kept (27ft=8.23m columns + entablature/cornice fits); low roof total 10.35m.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/73001051.py
model_file: models/montana/deer_lodge/models-by-gers/f0ad56e4-13b9-4443-a8db-981ac54afbee.gltf
index: models/montana/deer_lodge/index.yaml
---

# 73001051 — Hearst Free Library

Main and 4th Sts., Anaconda, Deer Lodge County, Montana.

Status **finished**. GERS `f0ad56e4-13b9-4443-a8db-981ac54afbee`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/73001051.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- lot 150 by 140 at the corner of Main and Fourth streets
- building itself is 72x75, facing on Fourth
- two-story structure with a basement and a trussed roof
- selected pressed brick, the foundations and trimmings being of gray Gregson granite
- Eight granite steps, 38 feet long, lead up to a deep portico
- entablature resting on two massive granite columns

## Footprint mismatch

MINOR: Overture polygon 24.5x25.1m is ~2m larger in each dimension than text building 72x75ft (21.9x22.9m), possibly including steps/portico/lawn edge. Sculpted text dimensions aligned to polygon rotation, front on north edge facing Fourth, east side to Main. Cornice/eave 9.93m Overture height kept (27ft=8.23m columns + entablature/cornice fits); low roof total 10.35m.

## Gaps

- Rear elevation inferred (5 bays, plainer) - not photographed; west side mirrored from east/photo.
- Corinthian capitals simplified to trim capital blocks; tablet inscription not modeled (no lettering).
- Roof form: text 'trussed roof', photo shows very low hip/flat behind cornice - modeled low hip, exact pitch unknown.
- Brick color from B/W photo + pressed brick/granite/copper materials; copper shown weathered gray-green.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
