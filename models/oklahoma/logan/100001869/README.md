---
nrhp_ref: '100001869'
name: Benedictine Heights Hospital
state: oklahoma
county: logan
city: Guthrie
address: 2000 W. Warner St.
gers_id: 8dffbf91-95cb-4580-a4c4-a4468b2c1f0d
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.44907
lat: 35.881413
eave_height_m: 17.0
total_height_m: 19.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001869.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001869.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001869
sculpt: sculpt.py
anchor:
  lon: -97.44907
  lat: 35.881413
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001900000053ebfd46bb5c58c071ff91e9d0f041408e79782abb5c58c0ebe5779accf04140e3f3d434b95c58c06e686f95ccf04140e3f3d434b95c58c0cffb5af2d3f04140c433b275ba5c58c00bb8e7f9d3f04140c433b275ba5c58c087bf266bd4f04140a01518b2ba5c58c087bf266bd4f041405333b5b6ba5c58c0cffb5af2d3f041407c670f0fbc5c58c046747401d4f041402f85ac13bc5c58c04c039a63d4f0414003983270c05c58c087bf266bd4f04140b5b5cf74c05c58c0f9a81a18d4f041407308c14fc15c58c0bdec8d10d4f041408b61985dc15c58c0ca86dadbd2f04140b4dda925c25c58c0ca86dadbd2f0414067fb462ac25c58c0e877abf8d0f0414079f6a633c15c58c05ff0c407d1f0414079f6a633c15c58c053701d88d1f0414003983270c05c58c053701d88d1f04140eb3e5b62c05c58c04852d2c3d0f0414094c0e61cbc5c58c05a619fa5d0f04140e1a24918bc5c58c0657fea69d1f04140ca91297abb5c58c02ac35d62d1f04140ca91297abb5c58c0364305e2d0f0414053ebfd46bb5c58c071ff91e9d0f04140
  bbox:
  - -97.449351
  - 35.881243
  - -97.448804
  - 35.881482
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100001869 — Benedictine Heights Hospital

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Text-only (Photos PDF not digitized): 1926-48 Classical Revival, L-shaped five stories plus basement, flat roof stone parapet caps, red brick basement-4th, stucco 5th front/east, limestone foundation band/watertable/belt courses/sills, stone-clad central entrance frontispiece ~1.5 stories, ~225 hung windows many with transoms, two elevator penthouses, east wing four stories, west wing never built.

## Match decision

Chosen GERS `8dffbf91-95cb-4580-a4c4-a4468b2c1f0d` v2, score 90.0, dist 0.0 m,
area 692 m², sources OpenStreetMap, Microsoft ML Buildings, evidence ['point-in-footprint', 'dist 0.0m'].
point-in-footprint score 90; footprint is L/complex (main+east wing), boiler plant not modelled. Anchor = footprint ring vertex-mean (-97.449070, 35.881413), never the NRHP point
(-97.44908399999997, 35.88140000000004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 50×17 m block at frame centre (0, -8), u at -3°,
   front S, roof flat, eave 17.0 m / total 19.5 m.
2. Openings: 13 front bays, 4 side bays, floors [0, 3.4, 6.8, 10.2, 13.6], window (1.1, 1.9) m
   kind rect, main door on front.
3. Refinement: documented porch/tower/dome/bands/chimneys/dormers/signage as in sculpt.py;
   lettering not modelled. Palette wall [0.55, 0.32, 0.26, 1] roof [0.45, 0.46, 0.48, 1] accent [0.82, 0.78, 0.68, 1],
   texture brick.

Gaps/inference: no photos digitized; heights from five-story form; window rhythm regularised; identity confidence high, footprint complex. Unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or labelled absence) were the evidence base.

5. Judge fix (stage 5): cornice/parapet cap band and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front; entry transom light and continuous sill band. Addresses judge's largest discrepancy ("footprint complex: no photos digitized") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 100001869 Benedictine Heights Hospital
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-0 nomination text/photo-only evidence as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/4/3/3 = 3.20
Verdict: HELD
Largest discrepancy: footprint complex: no photos digitized
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Text-only (Photos PDF not digitized): 1926-48 Classical Revival, L-shaped five stories plus basement, flat roof stone parapet caps, red brick basement-4th, stucco 5th front/east, limestone foundation band/watertable/belt courses/sills, stone-clad central entrance frontispiece ~1.5 stories, ~225 hung windows many with transoms, two elevator penthouses, east wing four stories, west wing never built. Model: 1. Massing: footprint-rooted 50×17 m block at frame centre (0, -8), u at -3°, front S, roof flat, eave 17.0 m / total 19.5 m. 2. Openings: 13 front bays, 4 side bays, floors [0, 3.4, 6.8, 10.2, 13.6], window (1.1, 1.9) m kind rect, main door on front. 3. Refinement: documented porch/tower/dome/bands/chimneys/dormers/si Match: score 90.0, dist 0.0 m, area 692 m², sources OpenStreetMap, Microsoft ML Buildings, evidence ['point-in-footprint', 'dist 0.0m']. point-in-footprint score 90; footprint is L/complex (main+east wing), boiler plant not modelled. Anchor = footprint ring vertex-mean (-97.449070, 35.881413), never the NR Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (22 win calls, 8 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/3/4/3/3 = 3.20
Verdict: HELD
Largest discrepancy: footprint complex: no photos digitized
footprintProblem: complex
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds cornice/parapet cap band and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front; entry transom light and continuous sill band. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
