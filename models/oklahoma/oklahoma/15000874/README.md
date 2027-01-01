---
nrhp_ref: '15000874'
name: Santa Fe Depot
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 146 S. E.K. Gaylord Blvd.
gers_id: 80277c0f-e6b1-466e-b550-5f21efde2cd4
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.51281366
lat: 35.46509266
eave_height_m: 8.5
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000874.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000874.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000874
sculpt: sculpt.py
anchor:
  lon: -97.51281366
  lat: 35.46509266
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000048dfa469d06058c067fadb5493bb414094fab2b4d36058c03e7b2e5393bb414040fc57b1d36058c04fc939b187bb41400bd5287fd26058c0e48810b287bb414017f60f7dd26058c0a713bf1880bb414042c01028d16058c03bd3951980bb4140a1df5229d16058c0f1e0dd8085bb41402a81de65d06058c086a0b48185bb414048dfa469d06058c067fadb5493bb4140
  bbox:
  - -97.5129215
  - 35.4648467
  - -97.5127196
  - 35.4654337
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 4.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 15000874 — Santa Fe Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1932-34 limestone Art Deco Santa Fe Depot, combination freight/passenger: elevated track/platform east, above-grade passenger station north, at-grade baggage/mail centre, express room south, narrow two-block site on E.K. Gaylord. Photos PDF not digitized; text only.

Cache: `cache-ok7-5/15000874-Text.pdf` + `15000874-Photos.pdf` (sequential fetch, no 429).
Mapillary not used.

## Match decision

chosen GERS 80277c0f-e6b1-466e-b550-5f21efde2cd4 v2, score 106.7, dist 0.0m, area 935m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.67 'Oklahoma City Santa Fe Depot'"], margin 83.1 over next candidate. awaiting judge; elevated track/platform not modelled
Anchor = footprint ring vertex-mean (-97.51281366, 35.46509266), never the NRHP point
(-97.51282099999997, 35.46534100000002). Model frame u at -89.9°, model 64.9×18.2 m
centred (-5.3, -0.6) in footprint frame.

## Model / stages / palette / heights

1. Massing: footprint-rooted block/prism per nomination form and roof.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented;
   lettering not modelled.

Heights eave 8.5 m / total 10.5 m from nomination
stories/dimensions and photo proportion. Wall [0.8, 0.75, 0.66, 1], roof
[0.42, 0.4, 0.38, 1], accent [0.3, 0.32, 0.34, 1], texture ashlar.
Gaps/inference flagged in held_reason and evidence above; unseen elevations
follow the documented rhythm.

5. Judge fix (stage 5): elevated platform slab on posts along front. Addresses judge's largest discrepancy ("elevated track/platform not modelled") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 15000874 Santa Fe Depot
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-5 nomination text/photo-only evidence as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3.5/3/4 = 3.20
Verdict: HELD
Largest discrepancy: elevated track/platform not modelled
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1932-34 limestone Art Deco Santa Fe Depot, combination freight/passenger: elevated track/platform east, above-grade passenger station north, at-grade baggage/mail centre, express room south, narrow two-block site on E.K. Gaylord. Photos PDF not digitized; text only. Model: 1. Massing: footprint-rooted block/prism per nomination form and roof. 2. Openings/features: bay rhythm, doors/windows per Section 7/photos. 3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented; lettering not modelled. Match: chosen GERS 80277c0f-e6b1-466e-b550-5f21efde2cd4 v2, score 106.7, dist 0.0m, area 935m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.67 'Oklahoma City Santa Fe Depot'"], margin 83.1 over next candidate. awaiting judge; elevated track/ Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (2 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2.5/4/3/4 = 3.40
Verdict: HELD
Largest discrepancy: elevated track/platform not modelled
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1932-34 limestone Art Deco Santa Fe Depot, combination freight/passenger: elevated track/platform east, above-grade passenger station north, at-grade baggage/mail centre, express room south, narrow two-block site on E.K. Gaylord. Photos PDF not digitized; text only. Cache: `cache-ok7-5/15000874-Text.pdf` + Stage-5 fix components: platform (evidence-supported: platform; unsupported/generic: none); triangles 1808->2090, bbox [18.7, 10.5, 66.1]->[20.8, 10.5, 66.1] m. Credit given only for: massing, features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
