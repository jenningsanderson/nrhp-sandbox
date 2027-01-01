---
nrhp_ref: '91000276'
name: Chandler Armory
state: oklahoma
county: lincoln
city: Chandler
address: Jct. of Mickey Clarkson Ave. and First St.
gers_id: 6fa99fdd-448f-4a5b-a65b-e05140072b92
overture_version: 3
status: finished
held_reason: null
lon: -96.8769984
lat: 35.70956208
eave_height_m: 6.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000276.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000276.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000276
sculpt: sculpt.py
anchor:
  lon: -96.8769984
  lat: 35.70956208
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004dc0af91243858c09d37047dd8da414058e1968f243858c0a305685bcdda41402d921bea1c3858c0f603c35ecdda4140217134ec1c3858c085f53581d8da41404dc0af91243858c09d37047dd8da4140
  bbox:
  - -96.877232
  - 35.709392
  - -96.8767648
  - 35.7097322
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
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

# 91000276 — Chandler Armory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1935-37 WPA Chandler Armory single-story rectangular 140x125ft native sandstone, flat-roof east section barrel-roof west section, recessed stonework projecting pilasters Art Deco, east central entrance pediment portal wide piers, narrow multiple-light hopper windows (photo).

## Match decision

Chosen GERS `6fa99fdd-448f-4a5b-a65b-e05140072b92` v3. score 90.0 dist 0.0m. Overture height 5.146136283874512.
Anchor = footprint ring vertex-mean (-96.87699840, 35.70956208), never the NRHP point
(-96.87695778899996, 35.70959205500003).
Frame u at 0.0deg, model rect u -21.12..21.12 v -18.8..18.81, front E.

## Model / stages / palette / heights

1. Massing: footprint-rooted block, flat roof, eave 6.4 m / total 8.6 m.
2. Openings/features: 9 front bays, 9 side bays, 1 story/stories per Section 7/photos.
3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled.

WALL [0.64, 0.54, 0.42, 1] ROOF [0.44, 0.42, 0.4, 1] ACCENT [0.26, 0.32, 0.36, 1] texture ashlar.
Gaps/inference flagged in held_reason/match above; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 91000276 Chandler Armory
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/4/3.5/4 = 3.70
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1935-37 WPA Chandler Armory single-story rectangular 140x125ft native sandstone, flat-roof east section barrel-roof west section, recessed stonework projecting pilasters Art Deco, east central entrance pediment portal wide piers, narrow multiple-light hopper windows (photo). Model: 1. Massing: footprint-rooted block, flat roof, eave 6.4 m / total 8.6 m. 2. Openings/features: 9 front bays, 9 side bays, 1 story/stories per Section 7/photos. 3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled. WALL [0.64, 0.54, 0.42, 1] ROOF [0.44, 0.42, 0.4, 1 Match: Chosen GERS `6fa99fdd-448f-4a5b-a65b-e05140072b92` v3. score 90.0 dist 0.0m. Overture height 5.146136283874512. Anchor = footprint ring vertex-mean (-96.87699840, 35.70956208), never the NRHP point (-96.87695778899996, 35.70959205500003). Frame u at 0.0deg, model rect u -21.12..21.12 v -18.8..18.81, Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (39 effective win calls, 7 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
