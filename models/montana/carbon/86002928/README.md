---
nrhp_ref: '86002928'
nrhp_refs_all:
- '86002928'
name: Calvary Episcopal Church
state: montana
county: Carbon
county_slug: carbon
city: Red Lodge
address: 9 N. Villard Ave.
gers_id: f22787ea-dffa-40c2-851c-7b6ea057f381
status: finished
publishable: true
held_reason: null
lon: -109.2495592
lat: 45.1875778
eave_height_m: 4.32
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002928.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002928.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002928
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
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86002928.py
model_file: models/montana/carbon/models-by-gers/f22787ea-dffa-40c2-851c-7b6ea057f381.gltf
index: models/montana/carbon/index.yaml
---

# 86002928 — Calvary Episcopal Church

9 N. Villard Ave., Red Lodge, Carbon County, Montana.

Status **finished**. GERS `f22787ea-dffa-40c2-851c-7b6ea057f381`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002928.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- small one story, wood frame Calvary Episcopal Church
- projecting gabled entrance vestibule is centered in the main facade
- sheathed with drop siding
- asphalt shingle clad gable roof has open, overhanging eaves with closely-set shaped rafter ends
- gable ends are shingled with alternating rows of fish scale and octagonal shingles
- cross extends from the roof near the front facade

## Gaps

- FOOTPRINT MISMATCH (provisional low): footprint west ell/addition block is SW, text ell extends north from west rear; east front edge 9.11m wide vs photo proportion. Walls root in footprint, counts per text/photo; coordinator verify.
- Heights steep-gable photo proportion eave 3.80m ridge 8.55m cross 9.40m; Overture ML 4.32m ~eave, placeholder total 6.16m low.
- Fish-scale shingle pattern, purlin braces, CALVARY CHURCH lettering simplified (cross/quatrefoil bars only); hip/shed additions compressed into west block + SW hip addition.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
