---
nrhp_ref: 08000254
nrhp_refs_all:
- 08000254
name: Children's Farm Home School
state: oregon
county: Benton
county_slug: benton
city: Corvallis
address: 4455 US 20 NE.
gers_id: 535f0272-2d79-4c44-be20-5e5fbb681214
status: held
publishable: false
held_reason: HELD footprint solid 37x51m rectangle fills H-plan courts between end wings; uniform gabled
  block misrepresents H massing
lon: -123.216311
lat: 44.609375
eave_height_m: 6.8
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000254.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000254.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000254
quality:
  verdict: held
  held_reason: HELD footprint solid 37x51m rectangle fills H-plan courts between end wings; uniform gabled
    block misrepresents H massing
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: HELD footprint solid 37x51m rectangle fills H-plan courts between end wings; uniform
    gabled block misrepresents H massing
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: held | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/08000254.py
model_file: models/oregon/benton/models-by-gers/535f0272-2d79-4c44-be20-5e5fbb681214.gltf
index: models/oregon/benton/index.yaml
---

# 08000254 — Children's Farm Home School

4455 US 20 NE., Corvallis, Benton County, Oregon.

Status **held** — held: HELD footprint solid 37x51m rectangle fills H-plan courts between end wings; uniform gabled block misrepresents H massing. GERS `535f0272-2d79-4c44-be20-5e5fbb681214`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/08000254.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

HELD footprint solid 37x51m rectangle fills H-plan courts between end wings; uniform gabled block misrepresents H massing

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: held | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**08000254 — Children's Farm Home School, Corvallis**

Verdict: held
Source: SUBSTITUTE source labelled (NPS Photos/Text not digitized or embedded in Text); nomination text/description read where available
Evidence: 1st+raised basement Georgian Revival H-plan school,brick/stucco,central gable+hipped end wings W,central portico,octagonal domed cupola bell tower; Photos PDF not digitized, Text description/plan substitute labelled
Model: eave 6.8 m, total 10.5 m; GERS 535f0272-2d79-4c44-be20-5e5fbb681214; Overture footprint area 978 m2, queue height 6.1020941734313965, floors None, match score 55.0. Bespoke script pipeline/manual/08000254.py (footprint-rooted, no generic generator, no photo textures).
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were render azimuth hiding principal facade/portico/tower, roof ridge conflated with tower/cupola total on landmark buildings, and landmark features too small/hidden. Render2 fixes: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, belfry/dome/gallery features raised/enlarged, window height increased on tall civic facades where noted in script.
Held: HELD footprint solid 37x51m rectangle fills H-plan courts between end wings; uniform gabled block misrepresents H massing
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/08000254.py; models/oregon/by-gers/535f0272-2d79-4c44-be20-5e5fbb681214/model.gltf; models/oregon/by-gers/535f0272-2d79-4c44-be20-5e5fbb681214/metadata.json; render1; render2; 08000254-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read and substitute/embedded photos viewed (Photos PDF not digitized, labelled substitute); render2 compared side-by-side.
Largest discrepancy fix: held confirmed (solid footprint fills H-plan courts); octagonal domed cupola enlarged (TOTAL 10.5->13.0) and central portico strengthened per Sec7 plan/description substitute. Regenerated bespoke script (no procedural generator), render3 saved: render3.
Held reason: HELD footprint solid 37x51m rectangle fills H-plan courts between end wings; uniform gabled block misrepresents H massing
