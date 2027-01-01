---
nrhp_ref: '13000939'
name: Cherokee Terrace Apartments
state: oklahoma
county: garfield
city: Enid
address: ''
gers_id: 0d8b44fb-421e-49f3-8974-a519cf2a04c3
overture_version: 5
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.86927
lat: 36.3963414
eave_height_m: 6.4
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000939.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000939.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000939
sculpt: sculpt.py
anchor:
  lon: -97.86927
  lat: 36.3963414
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000be7e2d54a37758c040d35cb8bd3242400c4a873da37758c0c50bd8c4b8324240074e6cf4a07758c0c539eae8b8324240074e6cf4a07758c040016fdcbd324240be7e2d54a37758c040d35cb8bd324240
  bbox:
  - -97.8693438
  - 36.3962637
  - -97.8691989
  - 36.3964191
footprint_problem: complex
publishable: false
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 13000939 — Cherokee Terrace Apartments

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1930s PWA housing: eight 1-2 story brick-veneer apartment buildings in parallel rows, hip roofs (later replacement of flat), cantilevered entrance canopies, minimal ornament. Photos viewed (complex overviews). One representative building modelled; complex flagged.

## Match decision

Chosen GERS `0d8b44fb-421e-49f3-8974-a519cf2a04c3` v5, score 6.3, dist 33.7 m,
area 212.9 m², sources OpenStreetMap, Microsoft ML Buildings. candidate 213m2 apartment-row footprint in complex (score 34.2 tier), 8-building complex; modelled one building only, footprint_problem complex.
Anchor = footprint ring vertex-mean (-97.86927, 36.3963414), never the NRHP point [-97.86971536999994, 36.396290674000056].

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes, roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or substitute source where flagged).
3. Refinement: bands/cornices, chimneys, porch/canopy/tower/dome/signage elements as documented; lettering not modelled.
5. Judge fix (stage 5): vertical reveal strips and string course separating merged/addition masses on the front; entry steps at central door. Addresses judge's largest discrepancy ("footprint complex: complex, one building modelled") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

Heights eave 6.4 m / total 8.2 m from nomination form and photo
proportion. Wall [0.6, 0.32, 0.24, 1], roof [0.45, 0.3, 0.22, 1], accent [0.85, 0.82, 0.76, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge — 13000939 Cherokee Terrace Apartments
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-4 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: footprint complex: complex, one building modelled
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1930s PWA housing: eight 1-2 story brick-veneer apartment buildings in parallel rows, hip roofs (later replacement of flat), cantilevered entrance canopies, minimal ornament. Photos viewed (complex overviews). One representative building modelled; complex flagged. Model: 1. Massing: footprint-rooted block on footprint axes, roof form per nomination/photos. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or substitute source where flagged). 3. Refinement: bands/cornices, chimneys, porch/canopy/tower/dome/signage elements as documented; lettering not modelled. Match: score 6.3, dist 33.7 m, area 212.9 m², sources OpenStreetMap, Microsoft ML Buildings. candidate 213m2 apartment-row footprint in complex (score 34.2 tier), 8-building complex; modelled one building only, footprint_problem complex. Anchor = footprint ring vertex-mean (-97.86927, 36.3963414), never th Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (19 effective win calls, 2 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: footprint complex: complex, one building modelled
footprintProblem: complex
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds vertical reveal strips and string course separating merged/addition masses on the front; entry steps at central door. Footprint fit unchanged. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
