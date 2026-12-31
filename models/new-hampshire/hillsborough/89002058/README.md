---
nrhp_ref: 89002058
name: McClure--Hilton House
state: new-hampshire
county: hillsborough
city: Merrimack
address: 16 Tinker Rd.
gers_id: ae54e333-0598-4d9c-a63c-18e8b72b889b
overture_version: 2
status: finished
lon: -71.528691419
lat: 42.811413663
eave_height_m: 3.3
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89002058.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89002058.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89002058
sculpt: sculpt.py
anchor:
  lon: -71.528691419
  lat: 42.811413663
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000009a44bde0d3e151c071a6ae21dd674540b1cba612d4e151c07caa549ade6745402db6a4fed5e151c0d0f0660dde674540aa33ad03d6e151c065de4f32de6745409d37047dd8e151c065f8f47ddd6745404ac67b1fd8e151c04919ccbada674540fd8a9015d7e151c09c734b06db67454021ee450fd7e151c04f4ccdd4da67454086713788d6e151c00db963fbda674540398fd48cd6e151c04ea8f11cdb6745401618b2bad5e151c096ca8058db674540c86361e3d5e151c060b1868bdc6745409f888f99d5e151c0e8667fa0dc674540ec6af294d5e151c0a777f17edc67454087ea9c55d5e151c071ee6591dc6745403a083a5ad5e151c0711c78b5dc6745409a44bde0d3e151c071a6ae21dd674540
  bbox:
  - -71.5288384
  - 42.8113626
  - -71.528557
  - 42.8114808
publishable: true
held_reason: null
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 89002058 — McClure--Hilton House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

1.5-story Cape Cod, 5x3 bays, faces south, white clapboard, granite foundation, asphalt gable, large central brick chimney + secondary NE chimney, off-center 4-panel door w/ transom + low gable lattice porch, 9/6 sash, 1-story east wing (former woodshed) gable roof, wing south door+porch, 9/6 and triple 12/8 windows, east gable 2x 9/6. Barn across Tinker Rd is second contributing building, not in matched footprint.

## Match decision

assumptive: nearest <=25m (6.9m, score 33.1), house class, house+wing plan; all other candidates >180m; identity_held. Chosen GERS `ae54e333-0598-4d9c-a63c-18e8b72b889b` v2, score 33.1,
dist 6.9 m, area 167.7 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-71.528691419, 42.811413663), never the NRHP
point (-71.52868846399997, 42.81131202700004).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof/tower forms per nomination (u at 10°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys/dormers, porch/steps, parapets as documented; lettering not modelled.

Heights eave 3.3 m / total 6.4 m. Eave 3.3/total 6.4m: 1.5-story Cape form + photo proportion; Overture height 5.9m corroborates roof scale.
Unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Judge review — 89002058 McClure--Hilton House
Judge agent: separate judge (0db914d1-74fc-45a4-a69a-e93bf23dbe0f)
Final scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Entrance porches are flat slabs on posts, not the documented low gable lattice porch; rebuild with gabled lattice sides and brick-coloured chimneys.
footprintProblem: unsure-match
Cape main block plus lower east wing, stepped wing front and two chimneys match the 5x3-bay form in photos.
Front door/window rhythm, wing door and east-gable pair are regular; triple 12/8 wing window is simplified to singles.
White clapboard/dark asphalt palette is correct; black accent makes granite foundation and brick chimneys too dark.
Identity scrutiny: assumptive but only 6.9 m away, house+wing plan, all rivals >180 m; barn across road correctly excluded.
