---
nrhp_ref: '79001991'
name: Medicine Park Hotel and Annex
state: oklahoma
county: comanche
city: Medicine Park
address: E. Lake Dr.
gers_id: 9971e9e9-2936-433c-983d-940b145aac69
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -98.50162309999999
lat: 34.7281679
eave_height_m: 9.0
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001991.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001991.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001991
sculpt: sculpt.py
anchor:
  lon: -98.50162309999999
  lat: 34.7281679
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000168acff819a058c0e3834314385d4140b6a970ba1ba058c06b7583b23a5d4140d229d9fb1ea058c05679a7a7345d41402851e56a1aa058c0194c0d7e2c5d4140fa939d2317a058c075e04158325d4140f36ed16e19a058c0af343a31355d414004920b291aa058c009c8f209345d41405d92b9e81aa058c00261a758355d4140168acff819a058c0e3834314385d4140
  bbox:
  - -98.5018911
  - 34.7279203
  - -98.5014123
  - 34.7283538
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79001991 — Medicine Park Hotel and Annex

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Medicine Park Hotel 'Outside Inn' 1908-09 cobblestone exterior on concrete, spacious 150-ft porch originally tree columns replaced by cobblestone columns, 1914 flat-roofed wood-frame second story, 1915-16 two-story annex cobblestone first/wood second with breezeway, 1939 third floor flat roof (burned 1949, later living quarters). Photo shows 3-story wood upper over cobblestone ground with deep porch. Section 7 read; Photos viewed.

## Match decision

score 90 point-in-footprint, margin 67.7; 941.7m2 hotel+annex merged; identity confident, complex flag.
Chosen GERS `9971e9e9-2936-433c-983d-940b145aac69` v2, score 90.0, dist 0.0 m,
area 941.7 m², sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'].
Anchor = footprint ring vertex-mean (-98.50162309999999, 34.7281679), never the NRHP point [-98.50172801999997, 34.72819181600005].

## Model / stages / palette / heights

1. Massing: exact Overture footprint prism, 40.13×28.38 m on footprint axes (u at -47.2°,
   front at +v), documented roof form.
2. Openings/features: documented bay rhythm, doors and windows per Section 7/photos.
3. Refinement: identity features, bands/cornices, chimneys, porch/portico/tower/signs
   as documented; lettering not modelled.
5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; curved corner volumes at front ends (arc/curved plan); vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("hotel+annex merged; roof mass too steep/large over cobblestone ground floor, porch/breezeway approximated") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above.

Heights eave 9.0 m / total 11.2 m from nomination form, story count and photo
proportion. Gaps/inference flagged in held_reason and match decision; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos (or text-led where
labelled) were the evidence base.

## Judge reviews

# Judge — 79001991 Medicine Park Hotel and Annex
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3.5/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: hotel+annex merged; roof mass too steep/large over cobblestone ground floor, porch/breezeway approximated
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Medicine Park Hotel 'Outside Inn' 1908-09 cobblestone exterior on concrete, spacious 150-ft porch originally tree columns replaced by cobblestone columns, 1914 flat-roofed wood-frame second story, 1915-16 two-story annex cobblestone first/wood second with breezeway, 1939 third floor flat roof (burned 1949, later living quarters). Photo shows 3-story wood upper over cobblestone ground with deep porch. Section 7 read; Model: 1. Massing: exact Overture footprint prism, 40.13×28.38 m on footprint axes (u at -47.2°, front at +v), documented roof form. 2. Openings/features: documented bay rhythm, doors and windows per Section 7/photos. 3. Refinement: identity features, bands/cornices, chimneys, porch/portico/tower/signs as documented; letterin Match: score 90 point-in-footprint, margin 67.7; 941.7m2 hotel+annex merged; identity confident, complex flag. score 90.0, dist 0.0 m, area 941.7 m², sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean (-98.50162309999999, 3 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (28 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/3.5/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: hotel+annex merged; roof mass too steep/large over cobblestone ground floor, porch/breezeway approximated
footprintProblem: merged
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds central entry-porch gable and entablature over existing porch columns; curved corner volumes at front ends (arc/curved plan); vertical reveal strips and string course separating merged/addition masses on the front. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
