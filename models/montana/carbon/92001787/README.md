---
nrhp_ref: '92001787'
nrhp_refs_all:
- '92001787'
name: Brooder, Frank, House
state: montana
county: Carbon
county_slug: carbon
city: Fromberg
address: 303 North St.
gers_id: 8310cff2-ceaf-44fa-9db8-e20a56061a82
status: finished
publishable: true
held_reason: null
lon: -108.91091781111112
lat: 45.39419552222222
eave_height_m: 4.63
total_height_m: 10.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001787.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001787.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001787
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/92001787.py
model_file: models/montana/carbon/models-by-gers/8310cff2-ceaf-44fa-9db8-e20a56061a82.gltf
index: models/montana/carbon/index.yaml
anchor:
  lon: -108.91091781111112
  lat: 45.39419552222222
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000009000000383ea4294c3a5bc02917748c75b24640c7e182224c3a5bc0dbe9bde776b24640f62e39494e3a5bc022de3aff76b2464049449d5e4e3a5bc0bf9a030473b24640d90759164c3a5bc0e3e6afeb72b246409e4bcc0e4c3a5bc095b9f94674b24640cd2e29884b3a5bc0837c1a4174b246405cd207814b3a5bc0821abe8575b24640383ea4294c3a5bc02917748c75b24640
  bbox:
  - -108.9110333
  - 45.3941321
  - -108.9108584
  - 45.3942565
  index_anchor_offset_m: 2.16
---

# 92001787 — Brooder, Frank, House

303 North St., Fromberg, Carbon County, Montana.

Status **finished**. GERS `8310cff2-ceaf-44fa-9db8-e20a56061a82`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92001787.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- 2.5 story Colonial Revival house is square in plan, has a hipped roof, and a full-width front porch
- brick, laid in English bond; rests on a brick foundation
- corbeled brick chimneys are located at either end of the ridge
- gable resting on a three-sided pavilion is centered on the front facade
- Palladian window is located in the broken cornice of the pavilion's gable
- full-width front porch is enclosed with bands of fixed windows and plywood infill

## Gaps

- FOOTPRINT MISMATCH: ML footprint east bump merges pavilion+enclosed porch and omits north bay and west porch; bay/porch sculpted proud of footprint per text/photos.
- Enclosed (1950s) porch state sculpted, not 1909 open porch; removed south dormer not modeled; segmental arches simplified to flat lintels.
- Non-contributing garage separate, omitted; cottage windows behind enclosed porch obscured.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
