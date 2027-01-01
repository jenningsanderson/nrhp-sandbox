---
nrhp_ref: '77001093'
name: Reynolds, James E., House
state: oklahoma
county: le_flore
city: Cameron
address: E of Cameron off OK 112
gers_id: 2b3c9da9-600b-4854-b383-5e2a89eba6c4
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held assumptive nearest
  <=25m
lon: -94.53029811
lat: 35.13431162
eave_height_m: 7.0
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001093.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001093.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001093
sculpt: sculpt.py
anchor:
  lon: -94.53029811
  lat: 35.13431162
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000007e69f6e5f1a157c0839a6be22e9141402cfea5fbefa157c08ad9dce22b914140458e63daeda157c00b08ad872f9141405c0f1599efa157c0c3ab9b4132914140d9bdcbfbeea157c063e5e14e33914140e4349fcef0a157c0c7b88729369141405a4b5c22f2a157c0df1a33e433914140551e937bf0a157c028a5564e319141407e69f6e5f1a157c0839a6be22e914140
  bbox:
  - -94.5304037
  - 35.1341518
  - -94.5301424
  - 35.1344654
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues; awaiting independent judge; identity_held assumptive nearest
    <=25m
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 77001093 — Reynolds, James E., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Section 7 + photo: 1890 Reynolds Castle, stone, two octagonal towers at western corners with notched stone ramparts around tower/main roof edges, massively arched front porch up nine-foot-wide stone steps with curved railings, 12ft ceilings, front/back/side stone entrances. Photo shows crenellated round/octagonal towers.

## Match decision

Chosen GERS `2b3c9da9-600b-4854-b383-5e2a89eba6c4` v4, score 30.1, dist 9.9 m,
area 391.5 m², sources ['Microsoft ML Buildings']. score 30.1 dist 9.9m area 391.5m2, next candidate 301m away; assumptive nearest, identity_held.
Anchor = footprint ring vertex-mean (-94.53029811, 35.13431162), never the NRHP point
(-94.53005017999999, 35.13431044200007). Identity: identity_held assumptive nearest <=25m.

## Model / stages / palette / heights

1. Massing: footprint-rooted 20.0×16.0 m block on footprint axes
   (u at 46.1°, front at -v), roof form per evidence (flat).
2. Openings/features: bay rhythm (5 front / 4 side bays,
   2 floor(s)), doors/windows per Section 7/photos.
3. Refinement: bands/cornices/parapet, porch/tower/chimneys/signage as
   documented in sculpt.py comments; lettering not modelled.

Palette WALL [0.62, 0.55, 0.45, 1] ROOF [0.6, 0.55, 0.47, 1] ACCENT [0.2, 0.2, 0.22, 1] texture stone.
Heights eave 7.0 m / total 9.0 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or cited sources where not digitized) used.

5. Judge fix (stage 5): documented porch/portico: paired columns, flat porch roof and entablature band at central entry; sill band and central arched opening aligned on front face. Addresses judge's largest discrepancy ("identity/footprint held: assumptive nearest <=25m") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 77001093 Reynolds, James E., House
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok5-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: assumptive nearest <=25m
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + photo: 1890 Reynolds Castle, stone, two octagonal towers at western corners with notched stone ramparts around tower/main roof edges, massively arched front porch up nine-foot-wide stone steps with curved railings, 12ft ceilings, front/back/side stone entrances. Photo shows crenellated round/octagonal towers. Model: 1. Massing: footprint-rooted 20.0×16.0 m block on footprint axes (u at 46.1°, front at -v), roof form per evidence (flat). 2. Openings/features: bay rhythm (5 front / 4 side bays, 2 floor(s)), doors/windows per Section 7/photos. 3. Refinement: bands/cornices/parapet, porch/tower/chimneys/signage as documented in sculpt Match: score 30.1, dist 9.9 m, area 391.5 m², sources ['Microsoft ML Buildings']. score 30.1 dist 9.9m area 391.5m2, next candidate 301m away; assumptive nearest, identity_held. Anchor = footprint ring vertex-mean (-94.53029811, 35.13431162), never the NRHP point (-94.53005017999999, 35.13431044200007). Id Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (10 effective win calls, 7 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/4/4/3.5/2.5 = 3.50
Verdict: HELD
Largest discrepancy: identity/footprint held: assumptive nearest <=25m
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds documented porch/portico: paired columns, flat porch roof and entablature band at central entry; sill band and central arched opening aligned on front face. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
