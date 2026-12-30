---
nrhp_ref: '83002175'
nrhp_refs_all:
- '83002175'
name: Tanner, Albert H., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2248 NW Johnson St.
gers_id: e358ed53-9aed-4940-9b07-a5a4ee6e61d2
status: finished
publishable: true
held_reason: null
lon: -122.69754986923077
lat: 45.52816059999999
eave_height_m: 6.8
total_height_m: 11.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002175.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002175.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002175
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
source_script: pipeline/manual/83002175.py
model_file: models/oregon/multnomah/models-by-gers/e358ed53-9aed-4940-9b07-a5a4ee6e61d2.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69754986923077
  lat: 45.52816059999999
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d000000fadbf9d9a3ac5ec0ec3598e19ac34640dc943ce8a3ac5ec05cb7f75f9dc34640468a123ea5ac5ec07afeb4519dc34640946c7539a5ac5ec00faa1e7a9cc3464022dfa5d4a5ac5ec069ad68739cc346405e8429caa5ac5ec0c35ac6979ac34640469e7f16a6ac5ec06f5c6b949ac34640a5a6b805a6ac5ec0411251a797c346401723b7cba3ac5ec0b2857bc097c34640111ec8d5a3ac5ec04ca02d8c99c3464029047289a3ac5ec0a09e888f99c3464065c0fe90a3ac5ec04034f3e49ac34640fadbf9d9a3ac5ec0ec3598e19ac34640
  bbox:
  - -122.6976372
  - 45.5280656
  - -122.6974815
  - 45.5282402
  index_anchor_offset_m: 2.46
---

# 83002175 — Tanner, Albert H., House

2248 NW Johnson St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `e358ed53-9aed-4940-9b07-a5a4ee6e61d2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/83002175.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Tanner, Albert H., House (83002175) — Portland**

- Verdict: **publishable**
- Source: Nomination Text + Photos PDFs cached sequentially from NPS and read/viewed
- Evidence: 2.5st Stick shiplap hip bracketed eaves, N veranda wrap NE turned posts, gable 2st bay shingle pediment bullseye, 3 brick chimneys, dormers, photo N front
- Model: 2 modelled floors, eave 6.8 m, total 11.9 m, hip roof, principal-facade azimuth 0°
- Root: Overture footprint/GERS `e358ed53-9aed-4940-9b07-a5a4ee6e61d2`, footprint area 188 m², queue height 10.3 m / floors 3, match score 79.5 (medium), NRHP point distance 1.3 m
- Bespoke features: porch_front(b,FRONT,0.85,2.0,3.2,5); bay_front(b,FRONT,2,EAVE,0.72,2.8); chimneys(b,3,TOTAL); dormers_front(b,FRONT,1,EAVE,TOTAL)
- Render1 → render2: Render1 checked against nomination photo: principal facade, roof form and features visible; front-edge azimuth weighting and pitched-roof rise steepened where fan roof read too shallow (flat roofs: parapet/storefront rhythm checked, no geometry change needed beyond front-edge scoring).
- Review type: separate-pass same-agent review of render1/render2 against nomination photo/text (no independent reviewer available in this subagent; not claimed as independent)
- Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; B&W photos do not document paint colour; uniform eave over wings/additions/garages where evidence notes them is a massing approximation.
- Files: `pipeline/manual/83002175.py`, render1, render2, `models/oregon/by-gers/e358ed53-9aed-4940-9b07-a5a4ee6e61d2/model.gltf`, `models/oregon/by-gers/e358ed53-9aed-4940-9b07-a5a4ee6e61d2/metadata.json`

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side.
Largest discrepancy fix: wrap veranda deepened and 2st gabled bay enlarged per Sec7/N photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
