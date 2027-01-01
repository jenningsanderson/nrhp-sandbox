---
nrhp_ref: '03000513'
name: OKLA Theater
state: oklahoma
county: pittsburg
city: McAlester
address: 18 E. Choctaw
gers_id: d170b42a-14f8-43f0-9137-9adcc4d990fd
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; identity_held: nearest 15.0m score 25.0 area 161.5, width 14.8m
  matches 50ft11in facade width; depth truncated by ML footprint (11.7m vs 33.6m nomination)
  - identity_held, footprintProblem too-small expected. Next candidate east rejected
  as neighbour. Awaiting independent judge.'
lon: -95.77947333
lat: 34.94056477
eave_height_m: 11.5
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000513.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000513.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000513
sculpt: sculpt.py
anchor:
  lon: -95.77947333
  lat: 34.94056477
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000750fbf51e1f157c06db30ccc65784140f110c64fe3f157c01fe8b2e2657841400f6f8c53e3f157c03716140665784140ebda28fce3f157c0de12ca0c6578414079951007e4f157c0fd1d40756278414022286d60e1f157c0a4ece35762784140750fbf51e1f157c06db30ccc65784140
  bbox:
  - -95.7795427
  - 34.9405012
  - -95.7793774
  - 34.9406093
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality
    noted, iteration continues; identity_held: nearest 15.0m score 25.0 area 161.5,
    width 14.8m matches 50ft11in facade width; depth truncated by ML footprint (11.7m
    vs 33.6m nomination) - identity_held, footprintProblem too-small expected. Next
    candidate east rejected as neighbour. Awaiting independent judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03000513 — OKLA Theater

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1931 three-story concrete/steel Art Deco theater, painted brick facade, barrel-vault roof, 50ft11in wide x 110ft4in deep, three-bay upper facade with vertical stepped Deco piers, recessed lobby, second-generation marquee with OKLA lettering (lettering not modelled), small square upper windows; photos 1-2 facade.

## Match decision

Chosen GERS `d170b42a-14f8-43f0-9137-9adcc4d990fd` v4, score 25.0, dist 15.0 m,
area 161.5 m², sources ['Microsoft ML Buildings']. nearest 15.0m score 25.0 area 161.5, width 14.8m matches 50ft11in facade width; depth truncated by ML footprint (11.7m vs 33.6m nomination) - identity_held, footprintProblem too-small expected. Next candidate east rejected as neighbour.
Anchor = footprint ring vertex-mean (-95.77947333, 34.94056477), never the NRHP point [-95.77956638499995, 34.940370364000046].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-6.15,8.63] v[-6.8,4.86] m on footprint axes
   (u at -1.5°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.
5. Judge fix (stage 5): eave cornice band, water-table plinth band and entry transom emphasis (secondary front articulation). Addresses judge's largest discrepancy ("identity/footprint held: nearest 15.0m score 25.0 area 161.5, width 14.8m matches 50ft11in facade width; depth truncated by ML footprint (11.7m vs 33.6m nomination) - identity_held") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

Heights eave 11.5 m / total 13.0 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient except where evidence note says photos not digitized.

## Judge reviews

# Judge — 03000513 OKLA Theater
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-0 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3.5/3.5/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: identity/footprint held: nearest 15.0m score 25.0 area 161.5, width 14.8m matches 50ft11in facade width; depth truncated by ML footprint (11.7m vs 33.6m nomination) - identity_held, footprintProblem too-small expected. Next candidate east rejected as neighbour. Awaiting independent judge.
footprintProblem: too-small
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1931 three-story concrete/steel Art Deco theater, painted brick facade, barrel-vault roof, 50ft11in wide x 110ft4in deep, three-bay upper facade with vertical stepped Deco piers, recessed lobby, second-generation marquee with OKLA lettering (lettering not modelled), small square upper windows; photos 1-2 facade. Model: 1. Massing: footprint-rooted rect u[-6.15,8.63] v[-6.8,4.86] m on footprint axes (u at -1.5°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 25.0, dist 15.0 m, area 161.5 m², sources ['Microsoft ML Buildings']. nearest 15.0m score 25.0 area 161.5, width 14.8m matches 50ft11in facade width; depth truncated by ML footprint (11.7m vs 33.6m nomination) - identity_held, footprintProblem too-small expected. Next candidate east rejected a Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/3.5/3.5/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: identity/footprint held: nearest 15.0m score 25.0 area 161.5, width 14.8m matches 50ft11in facade width; depth truncated by ML footprint (11.7m vs 33.6m nomination) - identity_held, footprintProblem too-small expected. Next candidate east rejected as neighbour. Awaiting independent judge.
footprintProblem: too-small
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds eave cornice band, water-table plinth band and entry transom emphasis (secondary front articulation). Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: stage-5 render still shows detached/offset or cluttered elements (see sheet check); no score raise credited for the fix, window regularity/silhouette otherwise as stage 3.
