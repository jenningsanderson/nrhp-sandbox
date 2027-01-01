---
nrhp_ref: '84001620'
name: McLeod County Courthouse
state: minnesota
county: mcleod
city: Glencoe
address: 830 11th St., E.
gers_id: 2542ee30-c212-4698-911c-70e26f7e0b74
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; identity_held: merged complex footprint'
lon: -94.15082918
lat: 44.76958513
eave_height_m: 10.2
total_height_m: 12.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84001620.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84001620.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84001620
sculpt: sculpt.py
anchor:
  lon: -94.15082918
  lat: 44.76958513
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000025000000133ea594a18957c036f1c4628a624640071dbe96a18957c0128b732f8b62464024366964a18957c0a74a4a308b6246408a71a36da18957c08d8642ba8e624640e61f7d93a68957c0875341a08e62464087003b92a68957c08ecef9298e624640d803f74dab8957c01d5bcf108e6246405553ed2eab8957c0ed5d28058262464024986a66ad8957c05ea340fa81624640fb5dd89aad8957c0352493f8816246409b3e9699ad8957c0f9afbd6081624640a75f7d97ad8957c0a6cb07a98062464060820992ad8957c0849f38807e624640e304018dad8957c09d5d08837c6246400d3f9358ad8957c0c6dcb5847c624640fb01b452ad8957c0b0bac4477a6246400107a348ad8957c0b2b2c75576624640cc272b86ab8957c017ee015f76624640f7f4c76aa98957c0a6a8e96976624640dfb2f96ea98957c004abeae577624640d46938c0a78957c069e624ef77624640754af6bea78957c0165e937f77624640e05fa9d3a68957c093db9b8477624640283d1dd9a68957c0f195e59079624640c40ab77ca48957c0aacf7a9d79624640f3a55c86a48957c0436e2b627d6246402f62e98da48957c0e22b706880624640e8fa3e1ca48957c0a16af46a8062464005590520a48957c03b2982ee816246406b943f29a48957c0d99e0f85856246400146e1c4a18957c092d8a49185624640e90313c9a18957c0a9143b1a8762464024647b88a18957c0d393e81b876246406c41ef8da18957c0a8c64b378962464066811bcea18957c07e479e3589624640b97f76d1a18957c0a131ee618a624640133ea594a18957c036f1c4628a624640
  bbox:
  - -94.151221
  - 44.7692363
  - -94.1504756
  - 44.7699807
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality
    noted, iteration continues; identity_held: merged complex footprint'
  sculptor_agent: 8a58406f-a952-4956-aad7-9a4c698c1702
  judge_agent: 2eeef833-0435-4a34-a467-b2456adb43f6 (JUDGE.md complete before error)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84001620 — McLeod County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

McLeod County Courthouse: 1876 brick 2-story 48x70ft core remodelled behind 1909-12 large 2-story brick/stone Beaux-Arts front building, quoined corners, large entablatured windows, recessed central portico two Ionic columns, stone/brick balustrade roof, complex gables/hips, 1932-35 rear additions, 1958 west windowless brick addition stone base/cornice joined by recessed glass. 1910 photo viewed.

## Match decision

Chosen GERS `2542ee30-c212-4698-911c-70e26f7e0b74` v2, score 90.0, dist 0.0 m,
area 3342.8 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. Point-in 2542ee30 score90 area3342.8m2 bbox58.9x82.3m - whole courthouse complex merged; model 1909 front block + simplified rear/west additions within footprint, identity_held merged/complex.
Anchor = footprint ring vertex-mean (-94.15082918, 44.76958513), never the NRHP point [-94.15097887899998, 44.76971122400005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 58.9×82.3 m extent on footprint axes (u at 0.0°), roof/tower massing per nomination (subset rects where footprint is merged, see sculpt.py).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/plaques as documented; lettering not modelled.

Heights eave 10.2 m / total 12.8 m from nomination form and photo
proportion. Wall [0.58, 0.42, 0.34, 1], roof [0.34, 0.33, 0.35, 1], accent [0.24, 0.27, 0.32, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 84001620

Scores: 2/3/3/3/2 = 2.6
Verdict: HELD
Largest discrepancy: whole-complex merged footprint (3342.8 m2) with simplified rear/west additions and oversized hip roofs replacing the balustraded Beaux-Arts roofline
footprintProblem: too-big

Independent judge (separate from sculptor), cache-mn11: nomination Section 7 text and Photos viewed in cache, candidate render viewed, README/sculpt.py checked for features/footprint. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each); pass bar mean>=3.5, none<3, footprint>=3.

Front block, Ionic portico, quoined corners, entablature bands, balustrade posts and regular large windows are present, but render massing is dominated by large hip roofs and a hollow-looking west addition rather than the stone/brick balustrade and complex-but-low roof in the 1910 photo. Additions are blocky placeholders. Regression/detail: windows regular, portico columns correct count, no statue/spire issue; roof silhouette is the regression to fix first.
