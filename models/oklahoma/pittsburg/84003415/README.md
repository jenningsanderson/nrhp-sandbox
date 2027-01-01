---
nrhp_ref: '84003415'
name: Pittsburg County Courthouse
state: oklahoma
county: pittsburg
city: McAlester
address: Washington Ave.
gers_id: f68a6926-e16b-4537-94ab-4fa1d4b3595c
overture_version: 3
status: finished
held_reason: null
lon: -95.76719857
lat: 34.93308418
eave_height_m: 11.0
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003415.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003415.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003415
sculpt: sculpt.py
anchor:
  lon: -95.76719857
  lat: 34.93308418
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a000000951348e416f157c08f4f6d15697741401f0027ca14f157c024fe17be74774140b05f668e1bf157c01c1bcb05787741404b0a87391cf157c065355d4f7477414056f723a01df157c08195438b6c774140289364671bf157c03a5f47776b77414034cef0b01af157c0386744696f77414065ff3c0d18f157c07a8a1c226e774140294014cc18f157c08259fc016a774140951348e416f157c08f4f6d1569774140
  bbox:
  - -95.7674332
  - 34.9328944
  - -95.7668939
  - 34.9333503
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

# 84003415 — Pittsburg County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Pittsburg County Courthouse 1926: large U-shaped dark red brick + stone, raised rusticated granite basement, deeply recessed entrance between side wings, three stone archways with fluted Ionic columns, wide concrete stairs, entablature + balustraded balcony, arched first-floor windows, tall narrow second-floor windows with toplights + small stone balconies, projecting stone cornice, 1926 pediment.

## Match decision

Chosen GERS `f68a6926-e16b-4537-94ab-4fa1d4b3595c` v3, score 115.0, dist 0.0 m,
area 1381.2 m², sources ['OpenStreetMap']. score 115.0 point-in-footprint name-sim 1.00 area 1381.2; annex candidate rejected (different building). U-plan approximated within footprint frame.
Anchor = footprint ring vertex-mean (-95.76719857, 34.93308418), never the NRHP point [-95.76700970299999, 34.93317570700003].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-15.55,25.52] v[-21.41,17.87] m on footprint axes
   (u at 73.4°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 11.0 m / total 12.2 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient except where evidence note says photos not digitized.

## Judge reviews

# Judge — 84003415 Pittsburg County Courthouse
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-0 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Pittsburg County Courthouse 1926: large U-shaped dark red brick + stone, raised rusticated granite basement, deeply recessed entrance between side wings, three stone archways with fluted Ionic columns, wide concrete stairs, entablature + balustraded balcony, arched first-floor windows, tall narrow second-floor windows with toplights + small stone balconies, projecting stone cornice, 1926 pediment. Model: 1. Massing: footprint-rooted rect u[-15.55,25.52] v[-21.41,17.87] m on footprint axes (u at 73.4°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 115.0, dist 0.0 m, area 1381.2 m², sources ['OpenStreetMap']. score 115.0 point-in-footprint name-sim 1.00 area 1381.2; annex candidate rejected (different building). U-plan approximated within footprint frame. Anchor = footprint ring vertex-mean (-95.76719857, 34.93308418), never the NRHP poi Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (20 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
