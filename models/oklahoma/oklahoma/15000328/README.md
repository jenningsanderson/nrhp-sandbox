---
nrhp_ref: '15000328'
name: Czech Hall of Oklahoma City-Lodge Laska
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 515 SW. 6th St.
gers_id: 6b2ecfec-7ea5-4e07-83fb-a5bc831f941f
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.5219899
lat: 35.4592409
eave_height_m: 4.6
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000328.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000328.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000328
sculpt: sculpt.py
anchor:
  lon: -97.5219899
  lat: 35.4592409
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000726da818676158c097299c93cdba414017618a72696158c097299c93cdba414017618a72696158c089f667f5c4ba414077103b53686158c089f667f5c4ba4140726da818676158c089f667f5c4ba4140726da818676158c097299c93cdba4140
  bbox:
  - -97.522061
  - 35.4591357
  - -97.5219175
  - 35.4593987
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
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

# 15000328 — Czech Hall of Oklahoma City-Lodge Laska

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1924 one-story wood clapboard Czech Hall Lodge Laska, elaborate false front concealing front gable, arched centre stepping to corner columns, central flat-roof porch on square columns, paired 1/1 windows sides (four pairs each), exposed rafter ends, rear hipped addition, metal roof. Photos PDF not digitized; text only.

Cache: `cache-ok7-5/15000328-Text.pdf` + `15000328-Photos.pdf` (sequential fetch, no 429).
Mapillary not used.

## Match decision

chosen GERS 6b2ecfec-7ea5-4e07-83fb-a5bc831f941f v2, score 90.0, dist 0.0m, area 378m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'], margin 90.0 over next candidate. awaiting judge
Anchor = footprint ring vertex-mean (-97.52198990, 35.45924090), never the NRHP point
(-97.52195499999999, 35.45924800000006). Model frame u at 90.0°, model 29.1×13.0 m
centred (2.9, -0.1) in footprint frame.

## Model / stages / palette / heights

1. Massing: footprint-rooted block/prism per nomination form and roof.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented;
   lettering not modelled.

Heights eave 4.6 m / total 7.2 m from nomination
stories/dimensions and photo proportion. Wall [0.82, 0.78, 0.7, 1], roof
[0.45, 0.48, 0.5, 1], accent [0.45, 0.3, 0.22, 1], texture clapboard.
Gaps/inference flagged in held_reason and evidence above; unseen elevations
follow the documented rhythm.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; cornice/parapet cap band and raised front parapet; documented arched openings aligned on the front face. Addresses judge's largest discrepancy ("text/photo-only evidence; unseen elevations and secondary detail regularised/simplified") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 15000328 Czech Hall of Oklahoma City-Lodge Laska
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-5 nomination text/photo-only evidence as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/4/3/4 = 3.30
Verdict: HELD
Largest discrepancy: text/photo-only evidence; unseen elevations and secondary detail regularised/simplified
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1924 one-story wood clapboard Czech Hall Lodge Laska, elaborate false front concealing front gable, arched centre stepping to corner columns, central flat-roof porch on square columns, paired 1/1 windows sides (four pairs each), exposed rafter ends, rear hipped addition, metal roof. Photos PDF not digitized; text only. Model: 1. Massing: footprint-rooted block/prism per nomination form and roof. 2. Openings/features: bay rhythm, doors/windows per Section 7/photos. 3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented; lettering not modelled. Match: chosen GERS 6b2ecfec-7ea5-4e07-83fb-a5bc831f941f v2, score 90.0, dist 0.0m, area 378m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'], margin 90.0 over next candidate. awaiting judge Anchor = footprint ring vertex-mean (-97.52198990, 35.45924090),  Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (3 effective win calls, 7 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/4/3/4 = 3.40
Verdict: HELD
Largest discrepancy: text/photo-only evidence; unseen elevations and secondary detail regularised/simplified
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1924 one-story wood clapboard Czech Hall Lodge Laska, elaborate false front concealing front gable, arched centre stepping to corner columns, central flat-roof porch on square columns, paired 1/1 windows sides (four pairs each), exposed rafter ends, rear hipped addition, metal roof. Photos PDF not digitized; text Stage-5 fix components: porch_gable, parapet, arches (evidence-supported: porch_gable, parapet, arches; unsupported/generic: none); triangles 662->746, bbox [13.7, 6.7, 31.6]->[15.7, 6.7, 31.6] m. Credit given only for: openings. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
