---
nrhp_ref: '100006082'
name: Viewpoint
state: arizona
county: pima
city: Tucson
address: 2840 North Sunrock Ln.
gers_id: 39f807be-ce01-46a0-a777-f9e8f0657070
overture_version: 1
status: finished
held_reason: null
lon: -111.05419501
lat: 32.26142754
eave_height_m: 3.6
total_height_m: 5.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006082.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006082.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006082
  substitute_evidence: https://sah-archipedia.org/buildings/AZ-01-019-0070
sculpt: sculpt.py
anchor:
  lon: -111.05419501
  lat: 32.26142754
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000884dbf9f75c35bc06f754a5178214040ec095c6878c35bc0d4b0845a7821404081c9326978c35bc07b6bbb647721404081817bf978c35bc0a5ea6866772140403fc0fffb78c35bc06b7ccb41752140406fe877ab78c35bc041fd1d4075214040a49f15bd78c35bc0a6ae21dd74214040a6ab85a375c35bc0acb310d374214040884dbf9f75c35bc06f754a5178214040
  bbox:
  - -111.0542593
  - 32.2613777
  - -111.0540542
  - 32.2614854
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100006082 — Viewpoint

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Judith Chafee Viewpoint 1972-74: simple rectangle 2100sqft mortar-washed concrete block + rough/smooth poured concrete, white/gray/brown, two north clerestories full length, tripartite stepped north massing, north wall generously glazed, five projecting concrete sunscreens south/east, no west openings, oblique east entrance, carport SE, horizontal roofs between stepping wall planes. NPS PDFs not digitized; SAH Archipedia + Tucson Historic Preservation Foundation descriptions used.

## Match decision

Chosen GERS `39f807be-ce01-46a0-a777-f9e8f0657070` v1, score 90.0, dist 0.0 m,
area 214.0 m², sources OpenStreetMap. score 90.0 point-in-footprint, area 214.0m2 (~2100sqft house); 140.1m2 candidate 11m south rejected as separate guesthouse/1979 wing.
Second candidate: score 29.0, dist 11.0 m, area 140.1 m², GERS dc9802bc-7627-4936-a768-56dfe044ae24.
Anchor = footprint ring vertex-mean (-111.05419501, 32.26142754), never the NRHP point
(-111.05414839299999, 32.26142099600003).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses on footprint axes (u at 0°, modelled 18×11 m
   envelope, shrunk/offset within footprint where noted), roof form per evidence.
2. Openings/features: bay rhythm, doors/windows/porches/towers as documented;
   openings sit on modelled walls, walls/roofs panelized.
3. Refinement: parapet/coping/bands, chimneys only where documented, porch/balcony
   attached and legible, dark glass accent; no unevidenced dormers/signage.

Palette WALL [0.9, 0.88, 0.82, 1], ROOF [0.55, 0.53, 0.5, 1], ACCENT [0.13, 0.17, 0.19, 1], texture stucco — from documented
materials in Evidence. Heights eave 3.6 m / total 5.0 m from nomination
stories/dimensions and text proportion. Gaps/inference flagged in held_reason and
match decision; unseen elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 100006082 (Pima County, tranche az7-1)

Separate critical judge, never sculptor. Evidence: nomination Section 7 /
substitute text in sculptor cache and README; nomination Photos PDF is a
not-digitized stub for this tranche, so the model is text-led and no photo
comparison was possible — evidence limit labelled. Render of candidate.gltf
viewed (pipeline/render_gltf_png.py) and compared with text/palette.
Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 3.5/3/3.5/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: north clerestory/full glazing not verifiable from render viewpoint; stepped tripartite massing is coarse
footprintProblem: none

Critique: Rectangular stepped masses, five south sunscreens, east entry eyebrow, SE carport, blank west wall and white/gray concrete palette match substitute SAH/THPF evidence (NPS not digitized, labelled). Footprint 214 m2 matches ~2100 sq ft.

Regression/detail check: Sunscreens regular and documented count; no invented chimneys/dormers/signage. Openings behind sunscreens regular.
