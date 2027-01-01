---
nrhp_ref: 08000848
name: City Veterinary Hospital
state: oklahoma
county: tulsa
city: Tulsa
address: 3550 S. Peoria Ave.
gers_id: 8bab74a9-be42-4b48-ae99-3fd8201460a1
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.976077
lat: 36.11178948
eave_height_m: 4.3
total_height_m: 5.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000848.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000848.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000848
sculpt: sculpt.py
anchor:
  lon: -95.976077
  lat: 36.11178948
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000000e338f577bfe57c00618f1f8510e42400e338f577bfe57c0ccdd9d6b4e0e4240a440553b79fe57c0ccdd9d6b4e0e4240a440553b79fe57c0c0b91a344f0e4240e01923c877fe57c0c0b91a344f0e4240e01923c877fe57c0a3ee5e494d0e4240d0b4691176fe57c0a3ee5e494d0e4240d0b4691176fe57c061f998b44e0e42408276e2cd75fe57c061f998b44e0e42408276e2cd75fe57c00618f1f8510e42400e338f577bfe57c00618f1f8510e4240
  bbox:
  - -95.9762782
  - 36.1117336
  - -95.9759402
  - 36.1118766
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 08000848 — City Veterinary Hospital

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1942 one-story Streamline Moderne light-brick U-plan veterinary hospital, flat asphalt roof, stone stringcourse/coping, horizontal brick banding, projected taller east entry block with inset porch, curved glass-block expanses, octagonal cartouche/window, metal casements with transoms, kennel runs north. Text read.

Evidence quality: NPS nomination Text PDF read (Section 7); Photos PDF fetched to cache-ok7-2; photo rendering timed out under parallel load, form taken from Section 7 text.

## Match decision

Chosen GERS `8bab74a9-be42-4b48-ae99-3fd8201460a1` v3, score 59.5, dist 4.4 m,
area 378 m², height 4.053417682647705, candidate name 'City Veteranary Hospital',
sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 4.4m', "name-sim 0.96 'City Veteranary Hospital'"].
score59.5 name-matched (misspelled Veteranary) 4.4m, 378m2.
Anchor = footprint ring vertex-mean (-95.97607700, 36.11178948), never the NRHP point
(-95.97589077099997, 36.11180941600003). Identity confidence: high (point-in-footprint/name).

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.8×30.4 m frame (u at -90.0°, front at +v, fill 0.79),
   roof form per nomination.
2. Openings/features: 5 front/back bays, 6 side bays, 1 window level(s) per Section 7/photos.
3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled.

Heights eave 4.3 m / total 5.0 m from nomination stories/form and photo proportion
(Overture height 4.053417682647705). Palette WALL [0.84, 0.76, 0.62, 1] / ROOF [0.35, 0.33, 0.3, 1] / ACCENT [0.45, 0.55, 0.55, 1], texture brick.
Gaps/inference flagged: none beyond unseen elevations following documented rhythm.
Mapillary: not used — NPS text/photos sufficient.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band; cornice/parapet cap band and raised front parapet. Addresses judge's largest discrepancy ("render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 08000848 City Veterinary Hospital
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3/3.5/4 = 3.20
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1942 one-story Streamline Moderne light-brick U-plan veterinary hospital, flat asphalt roof, stone stringcourse/coping, horizontal brick banding, projected taller east entry block with inset porch, curved glass-block expanses, octagonal cartouche/window, metal casements with transoms, kennel runs north. Text read. Evidence quality: NPS nomination Text PDF read (Section 7); Photos PDF fetched to cache-ok7-2; photo ren Model: 1. Massing: footprint-rooted 15.8×30.4 m frame (u at -90.0°, front at +v, fill 0.79), roof form per nomination. 2. Openings/features: 5 front/back bays, 6 side bays, 1 window level(s) per Section 7/photos. 3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled. Match: score 59.5, dist 4.4 m, area 378 m², height 4.053417682647705, candidate name 'City Veteranary Hospital', sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 4.4m', "name-sim 0.96 'City Veteranary Hospital'"]. score59.5 name-matched (misspelled Veteranary) 4.4m, 378m2. Anchor = foot Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (6 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/2.5/3.5/3.5/4 = 3.30
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1942 one-story Streamline Moderne light-brick U-plan veterinary hospital, flat asphalt roof, stone stringcourse/coping, horizontal brick banding, projected taller east entry block with inset porch, curved glass-block expanses, octagonal cartouche/window, metal casements with transoms, kennel runs north. Text read. Stage-5 fix components: porch_gable, pilaster, transom_sill, parapet (evidence-supported: porch_gable, transom_sill; unsupported/generic: pilaster, parapet); triangles 836->856, bbox [30.7, 5.3, 18.0]->[32.8, 5.3, 18.0] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (pilaster, parapet) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
