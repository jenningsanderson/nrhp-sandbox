---
nrhp_ref: '82003679'
name: First United Methodist Church of Drumright
state: oklahoma
county: creek
city: Drumright
address: 115 N. Pennsylvania Ave.
gers_id: c8111dc7-4a4f-46f3-9f87-b32b7b6ca38f
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; footprint 549m2 vs 325m2 plan: annex/merged
  flagged identity_held'
lon: -96.60202142
lat: 35.98928199
eave_height_m: 6.2
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003679.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003679.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003679
sculpt: sculpt.py
anchor:
  lon: -96.60202142
  lat: 35.98928199
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000d9e08e81862658c0e28222cca3fe4140e3d8c4138b2658c0dc7d33d6a3fe41402ab638198b2658c09e78735d9dfe41403db4345c892658c0b5ba41599dfe4140dd94f25a892658c0088552c59efe4140e53224dd852658c0cdc8c5bd9efe414050734ddc852658c055ee4ff39ffe41405ddceb49852658c02b6fa2f19ffe414068fdd247852658c0065f3d93a2fe41403800d182862658c0595d9896a2fe4140d9e08e81862658c0e28222cca3fe4140
  bbox:
  - -96.6022399
  - 35.9891769
  - -96.6018848
  - 35.9893749
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; awaiting judge; footprint 549m2 vs 325m2 plan: annex/merged
    flagged identity_held'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003679 — First United Methodist Church of Drumright

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence
1927 English Gothic First United Methodist Church Drumright, ~35x100ft one-story, 77ft entrance tower east end, Gothic windows/vocabulary, flying buttresses N/S + tower, Roman-arch north windows, solid red-oak doors, rough Arkansas sandstone + Bedford limestone.
Cache: `cache-ok6-1/82003679-Text.pdf`, `82003679-Photos.pdf` (fetched sequentially, no 429).
Photo rendering via pdftoppm was very slow under parallel load; where not viewed, text is canonical and this is flagged above.

## Match decision
Chosen GERS `c8111dc7-4a4f-46f3-9f87-b32b7b6ca38f` v4, score 34.5, dist 5.5 m,
area 548.8 m², bbox 32.0×21.9 m, sources ['Microsoft ML Buildings'], evidence ['dist 5.5m'].
footprint 549m2 vs 325m2 plan: annex/merged flagged identity_held. Anchor = footprint ring vertex-mean (-96.60202142, 35.98928199), never NRHP point [-96.60230107499996, 35.98922815200007].

## Model / stages / palette / heights
1. Massing: footprint-rooted 32.0×21.9 m block (ANG 0, front E), gable_u roof, eave 6.2 m / total 10.5 m.
2. Openings/features: 6-bay × 1-floor front rhythm per Section 7/photos; unseen elevations follow documented rhythm (inference flagged).
3. Refinement: identity features in sculpt.py Stage 3 (porch/tower/canopy/bands/chimneys/signage as documented; lettering not modelled).
Palette WALL [0.7, 0.6, 0.48, 1] ROOF [0.38, 0.36, 0.34, 1] ACCENT [0.82, 0.76, 0.64, 1] texture stone, from evidence.
Gaps: footprint 549m2 vs 325m2 plan: annex/merged flagged identity_held. Mapillary not used — NPS/substitute evidence as above.

5. Judge fix (stage 5): pilaster/buttress strips at front corners and centre; vertical reveal strips and string course separating merged/addition masses on the front; entry steps at central door. Addresses judge's largest discrepancy ("identity/footprint held: footprint 549m2 vs 325m2 plan: annex/merged flagged identity_held") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 82003679 First United Methodist Church of Drumright
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-1 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: footprint 549m2 vs 325m2 plan: annex/merged flagged identity_held
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1927 English Gothic First United Methodist Church Drumright, ~35x100ft one-story, 77ft entrance tower east end, Gothic windows/vocabulary, flying buttresses N/S + tower, Roman-arch north windows, solid red-oak doors, rough Arkansas sandstone + Bedford limestone. Model: 1. Massing: footprint-rooted 32.0×21.9 m block (ANG 0, front E), gable_u roof, eave 6.2 m / total 10.5 m. 2. Openings/features: 6-bay × 1-floor front rhythm per Section 7/photos; unseen elevations follow documented rhythm (inference flagged). 3. Refinement: identity features in sculpt.py Stage 3 (porch/tower/canopy/ban Match: score 34.5, dist 5.5 m, area 548.8 m², bbox 32.0×21.9 m, sources ['Microsoft ML Buildings'], evidence ['dist 5.5m']. footprint 549m2 vs 325m2 plan: annex/merged flagged identity_held. Anchor = footprint ring vertex-mean (-96.60202142, 35.98928199), never NRHP point [-96.60230107499996, 35.9892281520 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (16 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: footprint 549m2 vs 325m2 plan: annex/merged flagged identity_held
footprintProblem: merged
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds pilaster/buttress strips at front corners and centre; vertical reveal strips and string course separating merged/addition masses on the front; entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
