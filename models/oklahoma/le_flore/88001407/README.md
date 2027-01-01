---
nrhp_ref: '88001407'
name: Tucker School
state: oklahoma
county: le_flore
city: Spiro
address: Off US 59
gers_id: ce2091f3-6317-4944-9612-fe0cfb37c116
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -94.73502833
lat: 35.29896149
eave_height_m: 4.0
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001407.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001407.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001407
sculpt: sculpt.py
anchor:
  lon: -94.73502833
  lat: 35.29896149
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000c5d9be910aaf57c0d0b3fe3b47a641407d24253d0caf57c0b26c414a47a64140a6badb500caf57c05c25b3d540a6414037983c5409af57c080715fbd40a641409cbc6d4b09af57c03743609b43a641405494a69c0aaf57c0c6fd47a643a64140c5d9be910aaf57c0d0b3fe3b47a64140
  bbox:
  - -94.7351267
  - 35.2988507
  - -94.7349423
  - 35.2990506
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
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

# 88001407 — Tucker School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Section 7 + photo: 1936-37 single-story L-shaped 69x28ft with 11x30ft extension, undressed/uncoursed native stone, intersecting stepped gabled roof, wood-shingle east/west gables, front entry at interior angle recessed behind arch, wood double-sash classroom windows to eaves, stone fence east (not modelled).

## Match decision

Chosen GERS `ce2091f3-6317-4944-9612-fe0cfb37c116` v4, score 90.0, dist 0.0 m,
area 272.3 m², sources ['Microsoft ML Buildings']. score 90 point-in-footprint area 272.3m2 extents 21.8x16.6m L-plan, margin 84.
Anchor = footprint ring vertex-mean (-94.73502833, 35.29896149), never the NRHP point
(-94.73499647899996, 35.29888420900005). Identity: identity ok.

## Model / stages / palette / heights

1. Massing: footprint-rooted 21.8×16.6 m block on footprint axes
   (u at -91.1°, front at -v), roof form per evidence (gable_u).
2. Openings/features: bay rhythm (5 front / 3 side bays,
   1 floor(s)), doors/windows per Section 7/photos.
3. Refinement: bands/cornices/parapet, porch/tower/chimneys/signage as
   documented in sculpt.py comments; lettering not modelled.

Palette WALL [0.62, 0.55, 0.45, 1] ROOF [0.45, 0.45, 0.46, 1] ACCENT [0.2, 0.2, 0.22, 1] texture stone.
Heights eave 4.0 m / total 6.8 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or cited sources where not digitized) used.

5. Judge fix (stage 5): entry steps at central door. Addresses judge's largest discrepancy ("openings regularised and secondary documented detail simplified vs nomination/photo") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above.

## Judge reviews

# Judge — 88001407 Tucker School
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok5-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + photo: 1936-37 single-story L-shaped 69x28ft with 11x30ft extension, undressed/uncoursed native stone, intersecting stepped gabled roof, wood-shingle east/west gables, front entry at interior angle recessed behind arch, wood double-sash classroom windows to eaves, stone fence east (not modelled). Model: 1. Massing: footprint-rooted 21.8×16.6 m block on footprint axes (u at -91.1°, front at -v), roof form per evidence (gable_u). 2. Openings/features: bay rhythm (5 front / 3 side bays, 1 floor(s)), doors/windows per Section 7/photos. 3. Refinement: bands/cornices/parapet, porch/tower/chimneys/signage as documented in sc Match: score 90.0, dist 0.0 m, area 272.3 m², sources ['Microsoft ML Buildings']. score 90 point-in-footprint area 272.3m2 extents 21.8x16.6m L-plan, margin 84. Anchor = footprint ring vertex-mean (-94.73502833, 35.29896149), never the NRHP point (-94.73499647899996, 35.29888420900005). Identity: identity  Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (6 effective win calls, 2 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3/3/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds entry steps at central door. Footprint fit unchanged. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
