---
nrhp_ref: '100008453'
name: St. Ann’s Home for the Aged
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 3825 NW 19th St.
gers_id: 69ff9db0-c240-4e27-a027-0f44aec59e15
overture_version: 3
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.58671131
lat: 35.48976246
eave_height_m: 9.5
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100008453.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100008453.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100008453
sculpt: sculpt.py
anchor:
  lon: -97.58671131
  lat: 35.48976246
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000025000000323d6189876558c0ee28290bbabe414030e939338b6558c003acfa01b4be41405ff70c978b6558c03f688709b4be41401e3691998b6558c0b99f9d1dbabe41402f562f1a8d6558c08f20f01bbabe41407017ab178d6558c02d2ba803b4be41408ee89e758d6558c0456d76ffb3be414010069e7b8f6558c0968d7340b7be41402e0840378f6558c07ed5dbb0b7be4140ece703b88f6558c019ae0e80b8be414080a1a245916558c0737511f0b5be4140ec2983b4906558c0d369dd06b5be414098cf0369906558c0df2b0483b5be4140c29668da8f6558c0921e2b9db4be41403dff2c4c956558c0255987a3abbe414055e87239946558c02c369ce8a9be4140f5ae8bec946558c086c954c1a8be41409c0a0275946558c063693b01a8be4140fc43e9c1936558c009d68228a9be41404afbd5d2926558c02d5679a7a7be4140cfd72c978d6558c064085b47b0be4140d6c8aeb48c6558c08e870849b0be4140ff475cb68c6558c089d00836aebe4140ee0a7db08c6558c0906b9e7eabbe4140f42911f28b6558c0baea4b80abbe4140d6cb4aee8b6558c054eb5800aebe4140dce742f68b6558c0b806b64ab0be4140950d6b2a8b6558c076453a4db0be4140cdd94ccf856558c0691206afa7be41401b070374846558c0eb7420eba9be41403fc6dcb5846558c02cc0d254aabe4140e0922ddc836558c0010ddbbbabbe41403937b753846558c0256df47bacbe4140c8957a16846558c07efa74e1acbe4140193d128a886558c0d4275e0ab4be4140c7478b33866558c08a3bdee4b7be4140323d6189876558c0ee28290bbabe4140
  bbox:
  - -97.5872374
  - 35.4894914
  - -97.5861731
  - 35.4900548
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.0
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100008453 — St. Ann’s Home for the Aged

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (substitute web/OHS/GSA evidence; NPS Text and Photos PDFs are not-digitized placeholders)

Substitute nomination excerpt: opened 1950, two-story Modernistic modified Kirkbride/batwing plan with five wings radiating from central core, brick and concrete structure, stone details, flat roof behind short parapet, enclosed porches and later front portico. Mapillary not used.

## Match decision

Chosen GERS `69ff9db0-c240-4e27-a027-0f44aec59e15` v3, score 120.0, margin 90.0 over next coordinator candidate, dist 0.0 m, area 2532.1 m2, Overture name
null, sources ["OpenStreetMap", "Microsoft ML Buildings"]. Coordinator candidate retained after true-nearest/size/name check.
Anchor = footprint ring vertex-mean (-97.58671131, 35.48976246), never the NRHP point
([-97.58661399999994, 35.489767500000056]). Identity/evidence flags: identity confident by point-in/polygon footprint; evidence_held: nomination not digitized; complex batwing footprint.

## Model / stages / palette / heights

1. Massing: footprint-rooted 67.7 x 43.6 m frame at 0.1 degrees
   (footprint fill 0.42), roof/massing form `stann` from the evidence above.
2. Openings/features: 15-bay principal rhythm and 2-floor/opening
   organization as documented or explicitly inferred in the evidence note.
3. Refinement: bands/cornices, porch/tower/chimney/signage or other documented
   features for this building; lettering not modelled.

Palette wall [0.55, 0.3, 0.24, 1], roof [0.4, 0.38, 0.36, 1], accent [0.82, 0.78, 0.68, 1], texture `brick`.
Heights eave 9.5 m / total 10.5 m from documented form/story count and
footprint scale. Gaps/inference and unseen elevations are flagged above;
unseen elevations follow the documented rhythm rather than invented detail.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; cornice/parapet cap band and raised front parapet; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band. Addresses judge's largest discrepancy ("render: hollow frame with floating windows around central fragment; home massing largely missing") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 100008453 St. Ann\u2019s Home for the Aged
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-4 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 2/2/2.5/3.5/3 = 2.60
Verdict: HELD
Largest discrepancy: render: hollow frame with floating windows around central fragment; home massing largely missing
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Substitute nomination excerpt: opened 1950, two-story Modernistic modified Kirkbride/batwing plan with five wings radiating from central core, brick and concrete structure, stone details, flat roof behind short parapet, enclosed porches and later front portico. Model: 1. Massing: footprint-rooted 67.7 x 43.6 m frame at 0.1 degrees (footprint fill 0.42), roof/massing form `stann` from the evidence above. 2. Openings/features: 15-bay principal rhythm and 2-floor/opening organization as documented or explicitly inferred in the evidence note. 3. Refinement: bands/cornices, porch/tower/c Match: score 120.0, margin 90.0 over next coordinator candidate, dist 0.0 m, area 2532.1 m2, Overture name null, sources ["OpenStreetMap", "Microsoft ML Buildings"]. Coordinator candidate retained after true-nearest/size/name check. Anchor = footprint ring vertex-mean (-97.58671131, 35.48976246), never the Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (3 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 2/2/3/3.5/3 = 2.70
Verdict: HELD
Largest discrepancy: render: hollow frame with floating windows around central fragment; home massing largely missing
footprintProblem: complex
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Substitute nomination excerpt: opened 1950, two-story Modernistic modified Kirkbride/batwing plan with five wings radiating from central core, brick and concrete structure, stone details, flat roof behind short parapet, enclosed porches and later front Stage-5 fix components: porch_gable, parapet, pilaster, transom_sill (evidence-supported: porch_gable, parapet; unsupported/generic: pilaster, transom_sill); triangles 1979->1999, bbox [67.9, 9.5, 43.9]->[67.9, 9.8, 46.1] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (pilaster, transom_sill) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
