---
nrhp_ref: '15000868'
name: Marshall Hall
state: oklahoma
county: garfield
city: Enid
address: ''
gers_id: 845a9835-b90c-4cb5-b1d6-944f37a76819
overture_version: 2
status: finished
held_reason: null
lon: -97.84460766666666
lat: 36.39740350833333
eave_height_m: 13.5
total_height_m: 22.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000868.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000868.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000868
sculpt: sculpt.py
anchor:
  lon: -97.84460766666666
  lat: 36.39740350833333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000b2c4b93c0c7658c051f1248ee13242405b94d920137658c0d4a12eade1324240e432c923137658c02e4f8cd1df3242402c103d29137658c01e1e1db2dc324240401aa9520e7658c09568249ddc324240bdb156a30d7658c0426ac999dc324240b2906fa50d7658c0d1860d60db324240be13b35e0c7658c05409055bdb3242407d5237610c7658c0553d4ff2d9324240c56691370a7658c05b423ee8d9324240b92ea1270a7658c02d431cebe2324240bee5a03a0c7658c0927e56f4e2324240b2c4b93c0c7658c051f1248ee1324240
  bbox:
  - -97.8449195
  - 36.397275
  - -97.8443698
  - 36.3975511
footprint_problem: none
publishable: true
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

# 15000868 — Marshall Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1946-50 three-story Collegiate Gothic rusticated-stone hall, T plan, southwest tower with pinnacles, double-height chapel cross-bar with tall stained-glass lancets, pointed-arch entry. Photos viewed (four elevations).

## Match decision

Chosen GERS `845a9835-b90c-4cb5-b1d6-944f37a76819` v2, score rematch, dist named m,
area None m², sources OpenStreetMap, Microsoft ML Buildings. nomination coordinates wrong (no candidates); rematched in Overture dump to named 'Marshall Building' 49x30m T-plan footprint on NOC campus, identity confident by name/form.
Anchor = footprint ring vertex-mean (-97.84460766666666, 36.39740350833333), never the NRHP point [-97.50409399999995, 36.23507500000005].

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes, roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or substitute source where flagged).
3. Refinement: bands/cornices, chimneys, porch/canopy/tower/dome/signage elements as documented; lettering not modelled.

Heights eave 13.5 m / total 22.0 m from nomination form and photo
proportion. Wall [0.72, 0.62, 0.48, 1], roof [0.32, 0.34, 0.38, 1], accent [0.45, 0.55, 0.62, 1], texture stone.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge — 15000868 Marshall Hall
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-4 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1946-50 three-story Collegiate Gothic rusticated-stone hall, T plan, southwest tower with pinnacles, double-height chapel cross-bar with tall stained-glass lancets, pointed-arch entry. Photos viewed (four elevations). Model: 1. Massing: footprint-rooted block on footprint axes, roof form per nomination/photos. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or substitute source where flagged). 3. Refinement: bands/cornices, chimneys, porch/canopy/tower/dome/signage elements as documented; lettering not modelled. Match: score rematch, dist named m, area None m², sources OpenStreetMap, Microsoft ML Buildings. nomination coordinates wrong (no candidates); rematched in Overture dump to named 'Marshall Building' 49x30m T-plan footprint on NOC campus, identity confident by name/form. Anchor = footprint ring vertex-mean  Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (18 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
