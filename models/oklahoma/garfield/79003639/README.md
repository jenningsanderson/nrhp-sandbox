---
nrhp_ref: '79003639'
name: Rock Island Depot
state: oklahoma
county: garfield
city: Enid
address: ''
gers_id: bbe2e2b1-629a-47a8-b21d-4b4934bccf8c
overture_version: 5
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held, footprint shape diverges
lon: -97.87754486
lat: 36.3904644
eave_height_m: 4.8
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003639.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79003639.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79003639
sculpt: sculpt.py
anchor:
  lon: -97.87754486
  lat: 36.3904644
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000627a0ca0297858c03bb31314f531424015c95702297858c021d56652f93142409204e10a287858c0598d8065003242404ac274102a7858c0ee32b21a01324240010ddbbb2b7858c0d05845c9f5314240627a0ca0297858c03bb31314f5314240
  bbox:
  - -97.8776693
  - 36.3902917
  - -97.877444
  - 36.3906587
footprint_problem: too-small
publishable: false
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
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held, footprint shape diverges
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79003639 — Rock Island Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1926 depot, documented ~195x26ft, Spanish/Italian eclectic: stucco walls, red-tile hip roofs, central mission parapet gable with arched window, arched openings, long low wings. Photos viewed (SE, SW).

## Match decision

Chosen GERS `bbe2e2b1-629a-47a8-b21d-4b4934bccf8c` v5, score 32.7, dist 7.3 m,
area 454.9 m², sources OpenStreetMap, Microsoft ML Buildings. nearest 7.3m score 32.7, 455m2; documented area converges but footprint shorter/wider than 59x8m plan, identity_held, footprint_problem too-small.
Anchor = footprint ring vertex-mean (-97.87754486, 36.3904644), never the NRHP point [-97.87741874299996, 36.39042526600008].

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes, roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or substitute source where flagged).
3. Refinement: bands/cornices, chimneys, porch/canopy/tower/dome/signage elements as documented; lettering not modelled.
5. Judge fix (stage 5): sill band and central arched opening aligned on front face; cornice/parapet cap band and raised front parapet. Addresses judge's largest discrepancy ("identity/footprint held: , footprint shape diverges") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

Heights eave 4.8 m / total 7.4 m from nomination form and photo
proportion. Wall [0.82, 0.74, 0.6, 1], roof [0.55, 0.32, 0.24, 1], accent [0.45, 0.3, 0.22, 1], texture stucco.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge — 79003639 Rock Island Depot
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-4 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3.5/3.5/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: identity/footprint held: , footprint shape diverges
footprintProblem: too-small
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1926 depot, documented ~195x26ft, Spanish/Italian eclectic: stucco walls, red-tile hip roofs, central mission parapet gable with arched window, arched openings, long low wings. Photos viewed (SE, SW). Model: 1. Massing: footprint-rooted block on footprint axes, roof form per nomination/photos. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or substitute source where flagged). 3. Refinement: bands/cornices, chimneys, porch/canopy/tower/dome/signage elements as documented; lettering not modelled. Match: score 32.7, dist 7.3 m, area 454.9 m², sources OpenStreetMap, Microsoft ML Buildings. nearest 7.3m score 32.7, 455m2; documented area converges but footprint shorter/wider than 59x8m plan, identity_held, footprint_problem too-small. Anchor = footprint ring vertex-mean (-97.87754486, 36.3904644), nev Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (12 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/3.5/3.5/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: identity/footprint held: , footprint shape diverges
footprintProblem: too-small
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds sill band and central arched opening aligned on front face; cornice/parapet cap band and raised front parapet. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: stage-5 render still shows detached/offset or cluttered elements (see sheet check); no score raise credited for the fix, window regularity/silhouette otherwise as stage 3.
