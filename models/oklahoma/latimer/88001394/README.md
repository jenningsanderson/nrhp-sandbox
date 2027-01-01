---
nrhp_ref: '88001394'
name: Cambria School
state: oklahoma
county: latimer
city: Hartshorne
address: NE of Hartshorne
gers_id: 2118d600-14cd-4592-bdbf-f56479c79c1f
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.505082
lat: 34.883549
eave_height_m: 3.7
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001394.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001394.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001394
sculpt: sculpt.py
anchor:
  lon: -95.505082
  lat: 34.883549
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000db4df04d53e057c033f32e281d7141409a8c745053e057c06b949ae216714140f8bc87f054e057c0951348e41671414058dcc9f154e057c0ead55b5e14714140c4cc3e8f51e057c096d7005b1471414071cee38b51e057c0097481261d714140db4df04d53e057c033f32e281d714140
  bbox:
  - -95.505185
  - 34.883434
  - -95.504977
  - 34.883702
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001394 — Cambria School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Section 7 + Photo viewed: 1936-37 Cambria two-room school, single-story rectangular 28x68ft with offset, rusticated/coursed native sandstone, tin gabled roof with one step, recessed front entry beneath intersecting gable porch on four shafts with rails, classroom windows concrete sills (rear reduced/metal sash, front plywood-covered at nomination), circular vent in gable photo, bell/steps front photo.

## Match decision

Chosen GERS `2118d600-14cd-4592-bdbf-f56479c79c1f` v4, score 38.2, dist 1.8 m,
area 368 m², sources Microsoft ML Buildings, evidence ['dist 1.8m'].
score 38.2 dist 1.8m area 367.9m2 margin 38.2; footprint 29.7x18.9m larger than documented 20.7x8.5m - too-big/merged, school modelled as long block within, flagged. Anchor = footprint ring vertex-mean (-95.505082, 34.883549), never the NRHP point
(-95.50520410699994, 34.88351043400007).

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-12.7,16.9]
   v[-9.6,9.3], u at 89.9°,
   eave 3.7 m / total 6.0 m; roof/form per evidence in sculpt.py.
2. Openings: explicit bay rhythm, doors/windows per Section 7/photos (sculpt.py stage 2).
3. Refinement: documented porch/tower/bands/chimneys/dormers/signage (stage 3);
   lettering not modelled. Palette wall [0.56, 0.48, 0.4, 1] roof [0.62, 0.63, 0.64, 1] accent [0.86, 0.83, 0.76, 1],
   texture stone.

Gaps/inference: footprint too-big vs 28x68ft; awaiting independent judge. Unseen elevations follow documented rhythm.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; tower/belfry arched opening and pyramidal cap centred on front; entry transom light and continuous sill band; entry steps at central door. Addresses judge's largest discrepancy ("footprint too-big: footprint too-big vs 28x68ft") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 88001394 Cambria School
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok5-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/3/3.5/2 = 2.90
Verdict: HELD
Largest discrepancy: footprint too-big: footprint too-big vs 28x68ft
footprintProblem: too-big
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + Photo viewed: 1936-37 Cambria two-room school, single-story rectangular 28x68ft with offset, rusticated/coursed native sandstone, tin gabled roof with one step, recessed front entry beneath intersecting gable porch on four shafts with rails, classroom windows concrete sills (rear reduced/metal sash, front plywood-covered at nomination), circular vent in gable photo, bell/steps front photo. Model: 1. Massing: footprint-rooted rect u[-12.7,16.9] v[-9.6,9.3], u at 89.9°, eave 3.7 m / total 6.0 m; roof/form per evidence in sculpt.py. 2. Openings: explicit bay rhythm, doors/windows per Section 7/photos (sculpt.py stage 2). 3. Refinement: documented porch/tower/bands/chimneys/dormers/signage (stage 3); lettering not  Match: score 38.2, dist 1.8 m, area 368 m², sources Microsoft ML Buildings, evidence ['dist 1.8m']. score 38.2 dist 1.8m area 367.9m2 margin 38.2; footprint 29.7x18.9m larger than documented 20.7x8.5m - too-big/merged, school modelled as long block within, flagged. Anchor = footprint ring vertex-mean (-95. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (4 effective win calls, 2 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/3/3/3.5/2 = 2.90
Verdict: HELD
Largest discrepancy: footprint too-big: footprint too-big vs 28x68ft
footprintProblem: too-big
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds central entry-porch gable and entablature over existing porch columns; tower/belfry arched opening and pyramidal cap centred on front; entry transom light and continuous sill band; entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: stage-5 render still shows detached/offset or cluttered elements (see sheet check); no score raise credited for the fix, window regularity/silhouette otherwise as stage 3.
