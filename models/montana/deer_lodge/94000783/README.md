---
nrhp_ref: '94000783'
nrhp_refs_all:
- '94000783'
name: Methodist Episcopal Church of Anaconda
state: montana
county: Deer Lodge
county_slug: deer_lodge
city: Anaconda
address: Jct. of Oak and E. Third Sts.
gers_id: 5a3e2c21-031e-4253-9f5c-fe2ae04ab4c4
status: finished
publishable: true
held_reason: null
lon: -112.95123900000002
lat: 46.1283322
eave_height_m: 3.29
total_height_m: 17.98
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000783.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000783.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000783
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/94000783.py
model_file: models/montana/deer_lodge/models-by-gers/5a3e2c21-031e-4253-9f5c-fe2ae04ab4c4.gltf
index: models/montana/deer_lodge/index.yaml
anchor:
  lon: -112.95123900000002
  lat: 46.1283322
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000050000004b766c04e23c5cc0a585cb2a6c10474087c267ebe03c5cc0ed65db696b104740529b38b9df3c5cc0213f1bb96e104740164f3dd2e03c5cc0d95e0b7a6f1047404b766c04e23c5cc0a585cb2a6c104740
  bbox:
  - -112.951295
  - 46.128278
  - -112.951155
  - 46.128402
  index_anchor_offset_m: 1.38
---

# 94000783 — Methodist Episcopal Church of Anaconda

Jct. of Oak and E. Third Sts., Anaconda, Deer Lodge County, Montana.

Status **finished**. GERS `5a3e2c21-031e-4253-9f5c-fe2ae04ab4c4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000783.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- main body of the church is cruciform in plan with a high, intersecting gable roof
- square tower accentuates the southwest corner
- constructed of common bonded red brick
- Tall gothic arched windows with hood moldings and set with stained glass
- gables are buttressed on each corner
- large, central gothic window divided into a lower tripartate band beneath a large circular openings

## Gaps

- FOOTPRINT MISMATCH: ML rectangle 12.5x5.8m partial/low-provisional; sculpted ~32m incl. rear wing centred, axis 63deg from footprint.
- Eave 4.6/ridge 8.8/steeple 17.6 (twice building per S7); ML height 3.29 rejected. Rear-wing compass placement (east) and north bearing-wall strip inferred; stained glass flat slate, cross gold simplified to trim.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
