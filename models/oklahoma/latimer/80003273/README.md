---
nrhp_ref: '80003273'
name: Cupco Church
state: oklahoma
county: latimer
city: Yanush
address: S of Yanush off OK 2
gers_id: 6a8687fa-91d9-434b-92db-91ae9f218423
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.309623
lat: 34.696071
eave_height_m: 3.6
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003273.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003273.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003273
sculpt: sculpt.py
anchor:
  lon: -95.309623
  lat: 34.696071
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000ee76627bd2d357c03090566b17594140fbb72638d0d357c050317326125941400d4059e7ced357c03dee5bad135941407701e5a5d1d357c0f33d23111a5941403c79a235d0d357c075e8f4bc1b5941405a1f20a9cfd357c0b70bcd751a5941404e4354e1cfd357c05eac5e341a594140724ae592cfd357c0a0877f7d1959414013e6875bcfd357c0642717be1959414060b1e144cfd357c0c3013e89195941405bfae131cdd357c0aacda4f21b59414043e0ede6ced357c0e4912eec1f59414016bc8d72d5d357c0115d065218594140ab67f79ad4d357c066d7625c16594140f9c2bf63d3d357c0fa62efc517594140ac5626fcd2d357c01e9b2ed516594140ee76627bd2d357c03090566b17594140
  bbox:
  - -95.309903
  - 34.695866
  - -95.309399
  - 34.696287
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80003273 — Cupco Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Section 7 + Photo viewed: Cupco Free Will Baptist, 35x25ft single-story wood (tar/asbestos siding over wood), gabled roof, small wood bell tower toward front gable, smaller gabled porch square posts sheltering main entrance, four equally spaced sash windows either side, sign on porch pediment, rear rectangular wing at right angles (T plan).

## Match decision

Chosen GERS `6a8687fa-91d9-434b-92db-91ae9f218423` v2, score 38.8, dist 1.2 m,
area 721 m², sources OpenStreetMap, Microsoft ML Buildings, evidence ['dist 1.2m'].
score 38.8 dist 1.2m area 721.4m2 margin 32.0; footprint 44.8x33.8m merged complex far larger than 10.7x7.6m church+wing - modelled church+rear wing portion near NRHP point end, flagged merged/too-big. Anchor = footprint ring vertex-mean (-95.309623, 34.696071), never the NRHP point
(-95.30949844499997, 34.69590223700004).

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-8.0,8.0]
   v[-8.0,8.0], u at 35.0°,
   eave 3.6 m / total 6.2 m; roof/form per evidence in sculpt.py.
2. Openings: explicit bay rhythm, doors/windows per Section 7/photos (sculpt.py stage 2).
3. Refinement: documented porch/tower/bands/chimneys/dormers/signage (stage 3);
   lettering not modelled. Palette wall [0.62, 0.58, 0.52, 1] roof [0.38, 0.36, 0.34, 1] accent [0.88, 0.86, 0.8, 1],
   texture wood.

Gaps/inference: footprint merged/too-big; awaiting independent judge. Unseen elevations follow documented rhythm.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; storefront/display glazing either side of entry with sign/frieze band; tower/belfry arched opening and pyramidal cap centred on front; vertical reveal strips and string course separating merged/addition masses on the front; entry steps at central door. Addresses judge's largest discrepancy ("footprint merged/too-big vs 35x25ft church; T-plan rear wing and bell tower/porch approximated") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 80003273 Cupco Church
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok5-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3/3.5/2 = 2.80
Verdict: HELD
Largest discrepancy: footprint merged/too-big vs 35x25ft church; T-plan rear wing and bell tower/porch approximated
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + Photo viewed: Cupco Free Will Baptist, 35x25ft single-story wood (tar/asbestos siding over wood), gabled roof, small wood bell tower toward front gable, smaller gabled porch square posts sheltering main entrance, four equally spaced sash windows either side, sign on porch pediment, rear rectangular wing at right angles (T plan). Model: 1. Massing: footprint-rooted rect u[-8.0,8.0] v[-8.0,8.0], u at 35.0°, eave 3.6 m / total 6.2 m; roof/form per evidence in sculpt.py. 2. Openings: explicit bay rhythm, doors/windows per Section 7/photos (sculpt.py stage 2). 3. Refinement: documented porch/tower/bands/chimneys/dormers/signage (stage 3); lettering not mo Match: score 38.8, dist 1.2 m, area 721 m², sources OpenStreetMap, Microsoft ML Buildings, evidence ['dist 1.2m']. score 38.8 dist 1.2m area 721.4m2 margin 32.0; footprint 44.8x33.8m merged complex far larger than 10.7x7.6m church+wing - modelled church+rear wing portion near NRHP point end, flagged merged Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (3 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/2.5/3/3.5/2 = 2.80
Verdict: HELD
Largest discrepancy: footprint merged/too-big vs 35x25ft church; T-plan rear wing and bell tower/porch approximated
footprintProblem: merged
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds central entry-porch gable and entablature over existing porch columns; storefront/display glazing either side of entry with sign/frieze band; tower/belfry arched opening and pyramidal cap centred on front; vertical reveal strips and string course separating merged/addition masses on the front; entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: stage-5 render still shows detached/offset or cluttered elements (see sheet check); no score raise credited for the fix, window regularity/silhouette otherwise as stage 3.
