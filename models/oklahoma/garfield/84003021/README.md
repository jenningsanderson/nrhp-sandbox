---
nrhp_ref: '84003021'
name: Kimmell Barn
state: oklahoma
county: garfield
city: Enid
address: ''
gers_id: 20d0d859-a838-4b95-9462-cf87a13e8465
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held
lon: -97.53931779999999
lat: 36.362183725
eave_height_m: 5.2
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003021.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003021.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003021
sculpt: sculpt.py
anchor:
  lon: -97.53931779999999
  lat: 36.362183725
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000010a738b3826258c0ee201bed5d2e4240f10ef0a4856258c07ddb02f85d2e424039ec63aa856258c09643e6255a2e42405884acb8826258c073c9271a5a2e424010a738b3826258c0ee201bed5d2e4240
  bbox:
  - -97.5394083
  - 36.3621247
  - -97.5392273
  - 36.3622427
footprint_problem: none
publishable: false
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003021 — Kimmell Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1906 native-sandstone bank barn, documented 40x60ft, three levels, large arched wagon doorways (1906 date stone), 3ft round bullet windows in gables, square louvered cupola, corrugated-iron roof. Photos viewed (SW upper, SE lower, arch detail); photos show gable roof despite text 'hipped'.

## Match decision

Chosen GERS `20d0d859-a838-4b95-9462-cf87a13e8465` v4, score 14.9, dist 25.1 m,
area 207.7 m², sources Microsoft ML Buildings. candidate 25.1m score 14.9 but 208m2/16x13m converges with documented 40x60ft; assumptive identity_held.
Anchor = footprint ring vertex-mean (-97.53931779999999, 36.362183725), never the NRHP point [-97.53937759299998, 36.36189869200007].

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes, roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or substitute source where flagged).
3. Refinement: bands/cornices, chimneys, porch/canopy/tower/dome/signage elements as documented; lettering not modelled.
5. Judge fix (stage 5): dome/cupola volume with drum, cone and finial; sill band and central arched opening aligned on front face; entry steps at central door. Addresses judge's largest discrepancy ("identity/footprint held: identity_held") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

Heights eave 5.2 m / total 9.6 m from nomination form and photo
proportion. Wall [0.68, 0.55, 0.42, 1], roof [0.55, 0.52, 0.48, 1], accent [0.4, 0.32, 0.24, 1], texture stone.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge — 84003021 Kimmell Barn
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-4 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1906 native-sandstone bank barn, documented 40x60ft, three levels, large arched wagon doorways (1906 date stone), 3ft round bullet windows in gables, square louvered cupola, corrugated-iron roof. Photos viewed (SW upper, SE lower, arch detail); photos show gable roof despite text 'hipped'. Model: 1. Massing: footprint-rooted block on footprint axes, roof form per nomination/photos. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or substitute source where flagged). 3. Refinement: bands/cornices, chimneys, porch/canopy/tower/dome/signage elements as documented; lettering not modelled. Match: score 14.9, dist 25.1 m, area 207.7 m², sources Microsoft ML Buildings. candidate 25.1m score 14.9 but 208m2/16x13m converges with documented 40x60ft; assumptive identity_held. Anchor = footprint ring vertex-mean (-97.53931779999999, 36.362183725), never the NRHP point [-97.53937759299998, 36.361898 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (10 effective win calls, 2 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/4/3/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds dome/cupola volume with drum, cone and finial; sill band and central arched opening aligned on front face; entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
