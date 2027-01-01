---
nrhp_ref: 06000486
name: L'Ouverture Gymnasium
state: oklahoma
county: pittsburg
city: McAlester
address: Jct. of S 14th St. and E Chickasaw Ave.
gers_id: 0805c67f-8cb8-460f-8858-bc82f3e32542
overture_version: 4
status: finished
held_reason: null
lon: -95.751047
lat: 34.9256961
eave_height_m: 6.5
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000486.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000486.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000486
sculpt: sculpt.py
anchor:
  lon: -95.751047
  lat: 34.9256961
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000fe80070610f057c0bc26ffee787641408d8642ba0ef057c0ad8e77a27f76414026e0d74812f057c029626c7c8176414097da9c9413f057c038faf3c87a764140fe80070610f057c0bc26ffee78764140
  bbox:
  - -95.7511951
  - 34.9255656
  - -95.7508989
  - 34.9258266
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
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

# 06000486 — L'Ouverture Gymnasium

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1933-34 one-story rectangular native sandstone gymnasium, asphalt barrel roof, stone foundation, stepped stone parapet with concrete coping on north/front, stone buttresses, continuous concrete band as window header/sill, boarded single windows, two brick chimneys in stepped parapet, later brick addition west/front; photos SW/SE/NE.

## Match decision

Chosen GERS `0805c67f-8cb8-460f-8858-bc82f3e32542` v4, score 90.0, dist 0.0 m,
area 493.0 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 90.0 point-in-footprint area 493.0, margin 76.2; footprint 23.8x20.8m fits gym hall.
Anchor = footprint ring vertex-mean (-95.75104700, 34.92569610), never the NRHP point [-95.75094351099995, 34.925698734000036].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-11.9,11.9] v[-10.39,10.39] m on footprint axes
   (u at 72.3°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 6.5 m / total 8.2 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient except where evidence note says photos not digitized.

## Judge reviews

# Judge — 06000486 L'Ouverture Gymnasium
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-0 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1933-34 one-story rectangular native sandstone gymnasium, asphalt barrel roof, stone foundation, stepped stone parapet with concrete coping on north/front, stone buttresses, continuous concrete band as window header/sill, boarded single windows, two brick chimneys in stepped parapet, later brick addition west/front; photos SW/SE/NE. Model: 1. Massing: footprint-rooted rect u[-11.9,11.9] v[-10.39,10.39] m on footprint axes (u at 72.3°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 90.0, dist 0.0 m, area 493.0 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 90.0 point-in-footprint area 493.0, margin 76.2; footprint 23.8x20.8m fits gym hall. Anchor = footprint ring vertex-mean (-95.75104700, 34.92569610), never the NRHP point [-95.75094351099995, 34.9256987 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (13 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
