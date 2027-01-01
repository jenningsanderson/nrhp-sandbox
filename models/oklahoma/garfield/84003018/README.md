---
nrhp_ref: '84003018'
name: Garfield County Courthouse
state: oklahoma
county: garfield
city: Enid
address: ''
gers_id: 425c8793-29ad-4f87-86bf-e324719c2e21
overture_version: 2
status: finished
held_reason: null
lon: -97.879136925
lat: 36.397024925
eave_height_m: 13.0
total_height_m: 16.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003018.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003018.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003018
sculpt: sculpt.py
anchor:
  lon: -97.879136925
  lat: 36.397024925
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000008938e7f1457858c0f2b798fad4324240ac4dad08487858c01c3746fcd432424076ad1809487858c006d3d5c2d13242400b6def09487858c0433fae68ce3242408938e7f1457858c019c00067ce3242408938e7f1457858c0314a86d2cd324240c54263dc437858c09d8aafd1cd324240af09698d417858c0730b02d0cd324240af09698d417858c05b817c64ce32424015aa9b8b3f7858c0c6c1a563ce32424080eac48a3f7858c0f495f6bcd1324240eb2aee893f7858c0347914f8d432424091c2ab9b417858c0c938ebf8d4324240c762409b417858c08d62b9a5d5324240a8cd93c6437858c0222290a6d53242408938e7f1457858c0b6e166a7d53242408938e7f1457858c0f2b798fad4324240
  bbox:
  - -97.8793969
  - 36.3969059
  - -97.8788781
  - 36.3971452
footprint_problem: none
publishable: true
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

# 84003018 — Garfield County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1934 Art Deco courthouse: three-story faced-stone block, raised basement, stepped south facade with central false-front rising ~12ft above roof, raised entry with stairs, carved stone panels, vertical window piers. Photo viewed (south).

## Match decision

Chosen GERS `425c8793-29ad-4f87-86bf-e324719c2e21` v2, score 115.0, dist 0.0 m,
area 1131.8 m², sources OpenStreetMap, Microsoft ML Buildings. named Garfield County Courthouse, score 115 point-in, 1132m2; identity confident.
Anchor = footprint ring vertex-mean (-97.879136925, 36.397024925), never the NRHP point [-97.87926334599996, 36.39707758600008].

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes, roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or substitute source where flagged).
3. Refinement: bands/cornices, chimneys, porch/canopy/tower/dome/signage elements as documented; lettering not modelled.

Heights eave 13.0 m / total 16.8 m from nomination form and photo
proportion. Wall [0.78, 0.72, 0.62, 1], roof [0.5, 0.48, 0.45, 1], accent [0.35, 0.38, 0.42, 1], texture stone.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge — 84003018 Garfield County Courthouse
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-4 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1934 Art Deco courthouse: three-story faced-stone block, raised basement, stepped south facade with central false-front rising ~12ft above roof, raised entry with stairs, carved stone panels, vertical window piers. Photo viewed (south). Model: 1. Massing: footprint-rooted block on footprint axes, roof form per nomination/photos. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or substitute source where flagged). 3. Refinement: bands/cornices, chimneys, porch/canopy/tower/dome/signage elements as documented; lettering not modelled. Match: score 115.0, dist 0.0 m, area 1131.8 m², sources OpenStreetMap, Microsoft ML Buildings. named Garfield County Courthouse, score 115 point-in, 1132m2; identity confident. Anchor = footprint ring vertex-mean (-97.879136925, 36.397024925), never the NRHP point [-97.87926334599996, 36.39707758600008]. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (43 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
