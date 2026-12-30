---
nrhp_ref: '74001725'
nrhp_refs_all:
- '74001725'
name: West Union Baptist Church
state: oregon
county: Washington
county_slug: washington
city: West Union
address: W. Union Rd.
gers_id: c981bef3-5dde-44d2-ae1b-cd5cd8cc44ef
status: held
publishable: false
held_reason: 'HELD independent review: footprint 20x20m/194m2 irregular merged polygon contradicts 30x40ft
  church+vestibule in Sec7 - rematch'
lon: -122.9069471
lat: 45.5737322
eave_height_m: 4.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001725.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001725.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001725
quality:
  verdict: held
  held_reason: 'HELD independent review: footprint 20x20m/194m2 irregular merged polygon contradicts 30x40ft
    church+vestibule in Sec7 - rematch'
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: 'HELD independent review: footprint 20x20m/194m2 irregular merged polygon contradicts
    30x40ft church+vestibule in Sec7 - rematch'
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: held (DEMOTED from publishable)'
sculpt: sculpt.py
source_script: pipeline/manual/74001725.py
model_file: models/oregon/washington/models-by-gers/c981bef3-5dde-44d2-ae1b-cd5cd8cc44ef.gltf
index: models/oregon/washington/index.yaml
---

# 74001725 — West Union Baptist Church

W. Union Rd., West Union, Washington County, Oregon.

Status **held** — held: HELD independent review: footprint 20x20m/194m2 irregular merged polygon contradicts 30x40ft church+vestibule in Sec7 - rematch. GERS `c981bef3-5dde-44d2-ae1b-cd5cd8cc44ef`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/74001725.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

HELD independent review: footprint 20x20m/194m2 irregular merged polygon contradicts 30x40ft church+vestibule in Sec7 - rematch

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: held (DEMOTED from publishable)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**74001725 — West Union Baptist Church, West Union**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: meeting-hall rectangular clapboard church,projecting vestibule,low gable,inset square louvered belfry no spire (low cap modelled),tall side windows 3/side,photo SW
Model: eave 4.6 m, total 8.6 m; GERS c981bef3-5dde-44d2-ae1b-cd5cd8cc44ef; Overture footprint area 195 m2, queue height 7.3, floors None, match score 67.1. Bespoke script pipeline/manual/74001725.py (footprint-rooted, no generic generator, no photo textures).
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were render azimuth hiding principal facade/portico/tower, roof ridge conflated with tower/cupola total on landmark buildings, and landmark features too small/hidden. Render2 fixes: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, belfry/dome/gallery features raised/enlarged, window height increased on tall civic facades where noted in script.
Held: no
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/74001725.py; models/oregon/by-gers/c981bef3-5dde-44d2-ae1b-cd5cd8cc44ef/model.gltf; models/oregon/by-gers/c981bef3-5dde-44d2-ae1b-cd5cd8cc44ef/metadata.json; render1; render2; 74001725-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: held (DEMOTED from publishable)
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: DEMOTED held: footprint 20x20m/194m2 irregular merged polygon vs 30x40ft (111m2) meeting-hall church+vestibule; inset belfry enlarged and tall side windows added per SW photo/Sec7. Regenerated bespoke script (no procedural generator), render3 saved: render3.
Held reason: HELD independent review: footprint 20x20m/194m2 irregular merged polygon contradicts 30x40ft church+vestibule in Sec7 - rematch
