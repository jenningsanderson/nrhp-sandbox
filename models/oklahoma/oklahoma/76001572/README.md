---
nrhp_ref: '76001572'
name: Oklahoma State Capitol
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 22nd St. and Lincoln Blvd.
gers_id: 3b945de3-9260-4c8b-9c2c-95843ba102bf
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.50333036
lat: 35.49219204
eave_height_m: 21.0
total_height_m: 27.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001572.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001572.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001572
sculpt: sculpt.py
anchor:
  lon: -97.50333036
  lat: 35.49219204
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001e00000000f3dab6396058c00e677e3507bf41404f2f42c2416058c0b563343c07bf4140e4ee18c3416058c0feed57a604bf41405503835a426058c092ad2ea704bf4140dea1725d426058c05be1a7bbfcbe4140ded220bb416058c05be1a7bbfcbe41407392f7bb416058c009a7052ffabe4140c5364eaf396058c0392ba226fabe4140c5364eaf396058c039735996f9be4140602cc203396058c0a4b38295f9be41401e6b4606396058c0cb8dd8ddf2be4140d263a593366058c00d4f54dbf2be41404bb7802b346058c04e10d0d8f2be41408c78fc28346058c0c85b53c5f9be41402d5c5661336058c0339c7cc4f9be41402d5c5661336058c0922eec1ffabe4140d215116a2b6058c015b1e31afabe41403d563a692b6058c0cc54d2d4fcbe4140857b65de2a6058c0cc54d2d4fcbe41405bfcb7dc2a6058c0ec54545804bf4140babc395c2b6058c0ec54545804bf4140f05cce5b2b6058c0267b3a0d07bf4140b0f5566e336058c07979951007bf4140b0f5566e336058c02c0a606f07bf414009f6042e346058c0c1c9367007bf4140aad6c22c346058c07cd6355a0ebf41409ba333d5386058c03a15ba5c0ebf4140fbc275d6386058c03e75519907bf414000f3dab6396058c0d234289a07bf414000f3dab6396058c00e677e3507bf4140
  bbox:
  - -97.5040506
  - 35.4917861
  - -97.5026161
  - 35.4926258
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 4.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76001572 — Oklahoma State Capitol

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1917 Oklahoma State Capitol as nominated: six stories+basement, cross plan with pedimented central pavilions front/rear, low central tower base of never-built dome, E-W section ~472x136ft, N-S ~304x88ft, Georgia granite to 2nd floor, Indiana limestone above, Corinthian porticoes N/S, pilasters E/W. Photo viewed pre-dome.

Cache: `cache-ok7-5/76001572-Text.pdf` + `76001572-Photos.pdf` (sequential fetch, no 429).
Mapillary not used.

## Match decision

chosen GERS 3b945de3-9260-4c8b-9c2c-95843ba102bf v3, score 115.0, dist 0.0m, area 6899m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Oklahoma State Capitol'"], margin 102.0 over next candidate. awaiting judge; modelled as nominated (domeless) - 2002 dome/statue not in nomination evidence
Anchor = footprint ring vertex-mean (-97.50333036, 35.49219204), never the NRHP point
(-97.50342622399995, 35.49226631200003). Model frame u at -0.1°, model 130.0×92.8 m
centred (-0.3, 1.5) in footprint frame.

## Model / stages / palette / heights

1. Massing: footprint-rooted block/prism per nomination form and roof.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented;
   lettering not modelled.

Heights eave 21.0 m / total 27.0 m from nomination
stories/dimensions and photo proportion. Wall [0.82, 0.79, 0.72, 1], roof
[0.45, 0.43, 0.4, 1], accent [0.7, 0.66, 0.6, 1], texture ashlar.
Gaps/inference flagged in held_reason and evidence above; unseen elevations
follow the documented rhythm.

5. Judge fix (stage 5): tower/belfry arched opening and pyramidal cap centred on front; central entry-porch gable and entablature over existing porch columns; pilaster/buttress strips at front corners and centre. Addresses judge's largest discrepancy ("modelled as nominated (domeless) - 2002 dome/statue not in nomination evidence") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 76001572 Oklahoma State Capitol
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/4/3.5/4 = 3.50
Verdict: HELD
Largest discrepancy: modelled as nominated (domeless) - 2002 dome/statue not in nomination evidence
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1917 Oklahoma State Capitol as nominated: six stories+basement, cross plan with pedimented central pavilions front/rear, low central tower base of never-built dome, E-W section ~472x136ft, N-S ~304x88ft, Georgia granite to 2nd floor, Indiana limestone above, Corinthian porticoes N/S, pilasters E/W. Photo viewed pre-dome. Model: 1. Massing: footprint-rooted block/prism per nomination form and roof. 2. Openings/features: bay rhythm, doors/windows per Section 7/photos. 3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented; lettering not modelled. Match: chosen GERS 3b945de3-9260-4c8b-9c2c-95843ba102bf v3, score 115.0, dist 0.0m, area 6899m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Oklahoma State Capitol'"], margin 102.0 over next candidate. awaiting judge; modelled as nominat Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (1 effective win calls, 9 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2.5/4/3.5/4 = 3.50
Verdict: HELD
Largest discrepancy: modelled as nominated (domeless) - 2002 dome/statue not in nomination evidence
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1917 Oklahoma State Capitol as nominated: six stories+basement, cross plan with pedimented central pavilions front/rear, low central tower base of never-built dome, E-W section ~472x136ft, N-S ~304x88ft, Georgia granite to 2nd floor, Indiana limestone above, Corinthian porticoes N/S, pilasters E/W. Photo viewed Stage-5 fix components: tower, porch_gable, pilaster (evidence-supported: tower, pilaster; unsupported/generic: porch_gable); triangles 7523->7575, bbox [130.3, 27.0, 99.2]->[130.3, 27.0, 99.2] m. Credit given only for: none. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (porch_gable) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
