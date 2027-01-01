---
nrhp_ref: '88001398'
name: Arkoma School
state: oklahoma
county: le_flore
city: Arkoma
address: Arkoma and Blocker Sts.
gers_id: 671d3f79-c6fd-4fa3-a983-29f5a75e048c
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held size-convergence
  reassignment
lon: -94.43318116
lat: 35.35533412
eave_height_m: 4.2
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001398.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001398.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001398
sculpt: sculpt.py
anchor:
  lon: -94.43318116
  lat: 35.35533412
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009c78bdeab79b57c06d91b41b7dad41400b0e8a41bb9b57c0a21a40097dad414005f29139bb9b57c00377a04e79ad4140965cc5e2b79b57c063adeb6179ad41409c78bdeab79b57c06d91b41b7dad4140
  bbox:
  - -94.4333042
  - 35.3552645
  - -94.4330985
  - 35.3553805
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; awaiting independent judge; identity_held size-convergence
    reassignment
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001398 — Arkoma School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Section 7 + photo: 1936-37 single-story rectangular 74x42ft cut/coursed native sandstone, hipped roof, gable dormer without lights above front entry archway, recessed end doors behind archways, tall window bands with concrete sills; concrete-block addition attached (not modelled). Photo: central arched entry, ribbon windows either side.

## Match decision

Chosen GERS `671d3f79-c6fd-4fa3-a983-29f5a75e048c` v4, score 8.8, dist 31.2 m,
area 232.7 m², sources ['Microsoft ML Buildings']. REJECTED top point-in 1353.9m2 merged school complex and 1006.6m2 neighbour; chose candidate idx2 score 8.8 dist 31.2m area 232.7m2 extents 18.5x12.6m, size-convergence vs nomination 22.6x12.8m, identity_held.
Anchor = footprint ring vertex-mean (-94.43318116, 35.35533412), never the NRHP point
(-94.43350142699995, 35.35503421000004). Identity: identity_held size-convergence reassignment.

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.5×12.6 m block on footprint axes
   (u at 0.8°, front at -v), roof form per evidence (hip).
2. Openings/features: bay rhythm (0 front / 4 side bays,
   1 floor(s)), doors/windows per Section 7/photos.
3. Refinement: bands/cornices/parapet, porch/tower/chimneys/signage as
   documented in sculpt.py comments; lettering not modelled.

Palette WALL [0.62, 0.55, 0.45, 1] ROOF [0.38, 0.28, 0.2, 1] ACCENT [0.2, 0.2, 0.22, 1] texture stone.
Heights eave 4.2 m / total 6.4 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or cited sources where not digitized) used.

5. Judge fix (stage 5): storefront/display glazing either side of entry with sign/frieze band; sill band and central arched opening aligned on front face; ribbon/clerestory glazing band across front; dormer/gable window centred on front; entry steps at central door. Addresses judge's largest discrepancy ("identity/footprint held: size-convergence reassignment") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 88001398 Arkoma School
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok5-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: size-convergence reassignment
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + photo: 1936-37 single-story rectangular 74x42ft cut/coursed native sandstone, hipped roof, gable dormer without lights above front entry archway, recessed end doors behind archways, tall window bands with concrete sills; concrete-block addition attached (not modelled). Photo: central arched entry, ribbon windows either side. Model: 1. Massing: footprint-rooted 18.5×12.6 m block on footprint axes (u at 0.8°, front at -v), roof form per evidence (hip). 2. Openings/features: bay rhythm (0 front / 4 side bays, 1 floor(s)), doors/windows per Section 7/photos. 3. Refinement: bands/cornices/parapet, porch/tower/chimneys/signage as documented in sculpt.p Match: score 8.8, dist 31.2 m, area 232.7 m², sources ['Microsoft ML Buildings']. REJECTED top point-in 1353.9m2 merged school complex and 1006.6m2 neighbour; chose candidate idx2 score 8.8 dist 31.2m area 232.7m2 extents 18.5x12.6m, size-convergence vs nomination 22.6x12.8m, identity_held. Anchor = footpr Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: size-convergence reassignment
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds storefront/display glazing either side of entry with sign/frieze band; sill band and central arched opening aligned on front face; ribbon/clerestory glazing band across front; dormer/gable window centred on front; entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: stage-5 render still shows detached/offset or cluttered elements (see sheet check); no score raise credited for the fix, window regularity/silhouette otherwise as stage 3.
