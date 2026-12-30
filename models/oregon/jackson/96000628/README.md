---
nrhp_ref: '96000628'
nrhp_refs_all:
- '96000628'
name: Chavner Family House
state: oregon
county: Jackson
county_slug: jackson
city: Gold Hill
address: 12162 Blackwell Rd.
gers_id: 5be3dae4-0a10-4881-9a7d-c27b56ddf482
status: finished
publishable: true
held_reason: null
lon: -123.0353
lat: 42.4305358
eave_height_m: 7.4
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000628.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000628.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000628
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
source_script: pipeline/manual/96000628.py
model_file: models/oregon/jackson/models-by-gers/5be3dae4-0a10-4881-9a7d-c27b56ddf482.gltf
index: models/oregon/jackson/index.yaml
---

# 96000628 — Chavner Family House

12162 Blackwell Rd., Gold Hill, Jackson County, Oregon.

Status **finished**. GERS `5be3dae4-0a10-4881-9a7d-c27b56ddf482`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96000628.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Chavner Family House (96000628) — Gold Hill**

- Verdict: **publishable**
- Source: Nomination Text + Photos PDFs cached sequentially from NPS and read/viewed
- Evidence: 3st Queen Anne siding1st cedar shingle upper, S L porch wrap W turned posts balustrade, bay ornate gable, granite foundation, steep tower/gables in photo S front
- Model: 3 modelled floors, eave 7.4 m, total 11.6 m, gable roof, principal-facade azimuth 180°
- Root: Overture footprint/GERS `5be3dae4-0a10-4881-9a7d-c27b56ddf482`, footprint area 168 m², queue height 4.846451282501221 m / floors None, match score 78.9 (medium), NRHP point distance 3.3 m
- Bespoke features: tower_corner(b,FRONT,1,3.2,10.2,3.4,mat='wall',octagon=False); porch_front(b,FRONT,0.75,2.1,3.2,5); bay_front(b,FRONT,2,EAVE,0.25,2.7); chimneys(b,1,TOTAL)
- Render1 → render2: Render1 checked against nomination photo: principal facade, roof form and features visible; front-edge azimuth weighting and pitched-roof rise steepened where fan roof read too shallow (flat roofs: parapet/storefront rhythm checked, no geometry change needed beyond front-edge scoring).
- Review type: separate-pass same-agent review of render1/render2 against nomination photo/text (no independent reviewer available in this subagent; not claimed as independent)
- Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; B&W photos do not document paint colour; uniform eave over wings/additions/garages where evidence notes them is a massing approximation.
- Files: `pipeline/manual/96000628.py`, render1, render2, `models/oregon/by-gers/5be3dae4-0a10-4881-9a7d-c27b56ddf482/model.gltf`, `models/oregon/by-gers/5be3dae4-0a10-4881-9a7d-c27b56ddf482/metadata.json`

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side.
Largest discrepancy fix: square tower moved/enlarged to front, L porch widened per Sec7/S photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
