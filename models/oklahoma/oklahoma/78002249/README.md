---
nrhp_ref: '78002249'
name: Oklahoma Publishing Company Building
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 500 N. Broadway
gers_id: 6779357a-0a34-40f1-a7ad-ad28e8b04898
overture_version: 3
status: finished
held_reason: null
lon: -97.51398668
lat: 35.47212324
eave_height_m: 19.5
total_height_m: 21.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002249.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002249.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002249
sculpt: sculpt.py
anchor:
  lon: -97.51398668
  lat: 35.47212324
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000600000022e6ed63e06058c0e98f7a9972bc414065bc523be86058c090e854e872bc41405fb76345e86058c067ff4d3970bc4140d12a8e5ee86058c07dcad69f69bc4140c3f4bd86e06058c0d671fc5069bc414022e6ed63e06058c0e98f7a9972bc4140
  bbox:
  - -97.5141827
  - 35.471964
  - -97.5136957
  - 35.4722567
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

# 78002249 — Oklahoma Publishing Company Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1909 Oklahoma Publishing Co Building, five-story+basement Batesville marble/limestone, classical, composite capitals with federal eagles on full-height columns NW4+Broadway, entablature/frieze 4th-5th, terra-cotta frieze oval lights, balustrade dividers, copper spandrels, two Broadway entrances with clock/star. Overture name 'Buick Building'.

Cache: `cache-ok7-5/78002249-Text.pdf` + `78002249-Photos.pdf` (sequential fetch, no 429).
Mapillary not used.

## Match decision

chosen GERS 6779357a-0a34-40f1-a7ad-ad28e8b04898 v3, score 90.0, dist 0.0m, area 1360m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'], margin 90.0 over next candidate. awaiting judge
Anchor = footprint ring vertex-mean (-97.51398668, 35.47212324), never the NRHP point
(-97.51415008999999, 35.472023112000045). Model frame u at -1.4°, model 43.4×31.3 m
centred (4.3, -1.3) in footprint frame.

## Model / stages / palette / heights

1. Massing: footprint-rooted block/prism per nomination form and roof.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented;
   lettering not modelled.

Heights eave 19.5 m / total 21.0 m from nomination
stories/dimensions and photo proportion. Wall [0.82, 0.79, 0.72, 1], roof
[0.42, 0.4, 0.38, 1], accent [0.6, 0.48, 0.34, 1], texture ashlar.
Gaps/inference flagged in held_reason and evidence above; unseen elevations
follow the documented rhythm.

## Judge reviews

# Judge — 78002249 Oklahoma Publishing Company Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1909 Oklahoma Publishing Co Building, five-story+basement Batesville marble/limestone, classical, composite capitals with federal eagles on full-height columns NW4+Broadway, entablature/frieze 4th-5th, terra-cotta frieze oval lights, balustrade dividers, copper spandrels, two Broadway entrances with clock/star. Overture name 'Buick Building'. Model: 1. Massing: footprint-rooted block/prism per nomination form and roof. 2. Openings/features: bay rhythm, doors/windows per Section 7/photos. 3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented; lettering not modelled. Match: chosen GERS 6779357a-0a34-40f1-a7ad-ad28e8b04898 v3, score 90.0, dist 0.0m, area 1360m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'], margin 90.0 over next candidate. awaiting judge Anchor = footprint ring vertex-mean (-97.51398668, 35.47212324), Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (4 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
