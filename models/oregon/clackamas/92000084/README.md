---
nrhp_ref: '92000084'
nrhp_refs_all:
- '92000084'
name: Petzold, Richard B., Building
state: oregon
county: Clackamas
county_slug: clackamas
city: Oregon City
address: 714 Main St.
gers_id: 57b8c46e-cd4b-4bf3-90e6-be484fdbd0ca
status: finished
publishable: true
held_reason: null
lon: -122.60771226
lat: 45.35793594
eave_height_m: 8.4
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000084.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000084.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000084
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/92000084.py
model_file: models/oregon/clackamas/models-by-gers/57b8c46e-cd4b-4bf3-90e6-be484fdbd0ca.gltf
index: models/oregon/clackamas/index.yaml
anchor:
  lon: -122.60771226
  lat: 45.35793594
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000002c0fd253e4a65ec04f1b7a30cead4640456ee1d4e2a65ec0c55f49a8cfad4640a8e56267e5a65ec0344b02d4d4ad4640c526e8e5e6a65ec0be06335cd3ad46402c0fd253e4a65ec04f1b7a30cead4640
  bbox:
  - -122.6078429
  - 45.3578549
  - -122.6075947
  - 45.3580575
  index_anchor_offset_m: 2.3
---

# 92000084 — Petzold, Richard B., Building

714 Main St., Oregon City, Clackamas County, Oregon.

Status **finished**. GERS `57b8c46e-cd4b-4bf3-90e6-be484fdbd0ca`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92000084.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Petzold, Richard B., Building (92000084) — Oregon City**

- Verdict: **publishable**
- Source: Nomination Text + Photos PDFs cached sequentially from NPS and read/viewed
- Evidence: 2st Renaissance brick/stucco rusty-red flat built-up roof, NW facade archivolt entries ends, central storefront, dressed-stone ornament corbeled belt, 3 brick chimneys, photos NW facade
- Model: 2 modelled floors, eave 8.4 m, total 9.0 m, flat roof, principal-facade azimuth 315°
- Root: Overture footprint/GERS `57b8c46e-cd4b-4bf3-90e6-be484fdbd0ca`, footprint area 186 m², queue height 8.6 m / floors None, match score 79.3 (medium), NRHP point distance 2.0 m
- Bespoke features: storefront; arch; awning_front(b,FRONT,3.8,0.7,1.3); chimneys(b,2,TOTAL)
- Render1 → render2: Render1 checked against nomination photo: principal facade, roof form and features visible; front-edge azimuth weighting and pitched-roof rise steepened where fan roof read too shallow (flat roofs: parapet/storefront rhythm checked, no geometry change needed beyond front-edge scoring).
- Review type: separate-pass same-agent review of render1/render2 against nomination photo/text (no independent reviewer available in this subagent; not claimed as independent)
- Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; B&W photos do not document paint colour; uniform eave over wings/additions/garages where evidence notes them is a massing approximation.
- Files: `pipeline/manual/92000084.py`, render1, render2, `models/oregon/by-gers/57b8c46e-cd4b-4bf3-90e6-be484fdbd0ca/model.gltf`, `models/oregon/by-gers/57b8c46e-cd4b-4bf3-90e6-be484fdbd0ca/metadata.json`

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side.
Largest discrepancy fix: archivolt entries at both facade ends + corbelled belt course, awning removed per Sec7/NW photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
