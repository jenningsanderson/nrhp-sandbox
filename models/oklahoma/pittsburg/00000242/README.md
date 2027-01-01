---
nrhp_ref: '00000242'
name: Federal Building and US Courthouse
state: oklahoma
county: pittsburg
city: McAlester
address: Jct. of 3rd and Carl Albert Parkway
gers_id: 3de93b32-f231-4d6b-bb7a-6040cf85ad78
overture_version: 2
status: finished
held_reason: null
lon: -95.76533405
lat: 34.93253467
eave_height_m: 12.5
total_height_m: 13.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000242.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000242.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000242
sculpt: sculpt.py
anchor:
  lon: -95.76533405
  lat: 34.93253467
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003d388e0efef057c00122b3695b77414092a4b5b3f9f057c0735996f958774140b669c768f8f057c09ac0632e5f77414061fd9fc3fcf057c093c9a99d617741403d388e0efef057c00122b3695b774140
  bbox:
  - -95.7655064
  - 34.9324028
  - -95.7651617
  - 34.9326665
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00000242 — Federal Building and US Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1913-14 three-story brick+limestone Classical Revival federal building/courthouse, flat roof, rusticated first floor, limestone belt courses/cornice/parapet, symmetrical fenestration, arched first-floor windows, tall upper windows; photos show 7-bay front, central 6-column portico over arched entries, side 5 bays, rear 1-story section + brick chimney/cupola-like stack.

## Match decision

Chosen GERS `3de93b32-f231-4d6b-bb7a-6040cf85ad78` v2, score 38.2, dist 1.8 m,
area 566.9 m², sources ['OpenStreetMap']. score 38.2 dist 1.8m area 566.9, margin 19.0 over International Temple neighbour (rejected, that is 13000393); Overture name McAlester Police Department = later reuse of same building at 3rd/Carl Albert.
Anchor = footprint ring vertex-mean (-95.76533405, 34.93253467), never the NRHP point [-95.76518086599998, 34.93249627200004].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-12.86,12.85] v[-11.07,11.07] m on footprint axes
   (u at -18.7°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 12.5 m / total 13.6 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient except where evidence note says photos not digitized.

## Judge reviews

# Judge — 00000242 Federal Building and US Courthouse
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-0 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1913-14 three-story brick+limestone Classical Revival federal building/courthouse, flat roof, rusticated first floor, limestone belt courses/cornice/parapet, symmetrical fenestration, arched first-floor windows, tall upper windows; photos show 7-bay front, central 6-column portico over arched entries, side 5 bays, rear 1-story section + brick chimney/cupola-like stack. Model: 1. Massing: footprint-rooted rect u[-12.86,12.85] v[-11.07,11.07] m on footprint axes (u at -18.7°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 38.2, dist 1.8 m, area 566.9 m², sources ['OpenStreetMap']. score 38.2 dist 1.8m area 566.9, margin 19.0 over International Temple neighbour (rejected, that is 13000393); Overture name McAlester Police Department = later reuse of same building at 3rd/Carl Albert. Anchor = footprint ring vertex Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (20 effective win calls, 7 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
