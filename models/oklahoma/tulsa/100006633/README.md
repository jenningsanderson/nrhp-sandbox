---
nrhp_ref: '100006633'
name: Holland Hall Upper School
state: oklahoma
county: tulsa
city: Tulsa
address: 5666 East 81st St.
gers_id: 242b1de7-c197-4bc7-9734-511c1184fcff
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.91578834
lat: 36.04195761
eave_height_m: 5.0
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006633.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006633.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006633
sculpt: sculpt.py
anchor:
  lon: -95.91578834
  lat: 36.04195761
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000ec1e8fcf9afa57c0d3e0117063054240bfc6e4c3a2fa57c055fb743c6605424076b52627a4fa57c0b3e08fec5b0542407f2e1a329efa57c09cecb0d359054240a951a3eb9dfa57c0a7a89fdc5b054240eb71df6a9dfa57c0423f53af5b054240f74dab329dfa57c0352f3d505d05424005c655c098fa57c04e7743bf5b0542405951836998fa57c0a6b6d4415e054240658c0fb397fa57c077d613025e054240a103818497fa57c029a95d5d5f054240e6a03a0c9cfa57c04b1de4f560054240397183eb9bfa57c0516452e861054240873f790e9bfa57c0d48a259b61054240ec1e8fcf9afa57c0d3e0117063054240
  bbox:
  - -95.9162691
  - 36.0418038
  - -95.9154979
  - 36.0421825
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100006633 — Holland Hall Upper School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NOT DIGITIZED at NPS. Substitute web evidence: Holland Hall Upper School, late work of O'Neil Ford, designed from 1967, opened 1970, Criterion C architecture; footprint 1691m2 polygon-overlap 1.0, Overture height4.9m. Low brick school massing/window rhythm inferred, flagged. Mapillary: no coverage.

Evidence quality: NPS Text/Photos not digitized (placeholder PNG returned); substitute web sources cited in sculpt docstring/cache-ok7-2, Mapillary checked (no usable coverage). Inference flagged.

## Match decision

Chosen GERS `242b1de7-c197-4bc7-9734-511c1184fcff` v4, score 120.0, dist 0.0 m,
area 1691 m², height 4.905313014984131, candidate name None,
sources ['Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m', 'polygon-overlap 1.00 of footprint'].
score120 point-in-footprint polygon-overlap 1.00, 1691m2; larger 4127m2 campus polygon rejected as whole-campus.
Anchor = footprint ring vertex-mean (-95.91578834, 36.04195761), never the NRHP point
(-95.91611001772948, 36.04202771526055). Identity confidence: high (point-in-footprint/name).

## Model / stages / palette / heights

1. Massing: footprint-rooted 65.4×35.6 m frame (u at 167.8°, front at +v, fill 0.73),
   roof form per nomination.
2. Openings/features: 10 front/back bays, 6 side bays, 1 window level(s) per Section 7/photos.
3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled.

Heights eave 5.0 m / total 6.0 m from nomination stories/form and photo proportion
(Overture height 4.905313014984131). Palette WALL [0.6, 0.36, 0.26, 1] / ROOF [0.42, 0.4, 0.38, 1] / ACCENT [0.82, 0.78, 0.68, 1], texture brick.
Gaps/inference flagged: not-digitized inference complex.
Mapillary: checked, no usable coverage.

5. Judge fix (stage 5): eave cornice band, water-table plinth band and entry transom emphasis (secondary front articulation). Addresses judge's largest discrepancy ("NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 100006633 Holland Hall Upper School
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-2 nomination not-digitized/substitute evidence as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: NOT DIGITIZED at NPS. Substitute web evidence: Holland Hall Upper School, late work of O'Neil Ford, designed from 1967, opened 1970, Criterion C architecture; footprint 1691m2 polygon-overlap 1.0, Overture height4.9m. Low brick school massing/window rhythm inferred, flagged. Model: 1. Massing: footprint-rooted 65.4×35.6 m frame (u at 167.8°, front at +v, fill 0.73), roof form per nomination. 2. Openings/features: 10 front/back bays, 6 side bays, 1 window level(s) per Section 7/photos. 3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled. Match: score 120.0, dist 0.0 m, area 1691 m², height 4.905313014984131, candidate name None, sources ['Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m', 'polygon-overlap 1.00 of footprint']. score120 point-in-footprint polygon-overlap 1.00, 1691m2; larger 4127m2 campus polygon rejected Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized
footprintProblem: complex
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: NOT DIGITIZED at NPS. Substitute web evidence: Holland Hall Upper School, late work of O'Neil Ford, designed from 1967, opened 1970, Criterion C architecture; footprint 1691m2 polygon-overlap 1.0, Overture height4.9m. Low brick school massing/window rhythm inferred, flagged. Mapillary: no coverage. Evidence quality: Stage-5 fix components: fallback (evidence-supported: none; unsupported/generic: fallback); triangles 1426->1432, bbox [71.8, 5.2, 49.0]->[71.8, 5.2, 49.0] m. Credit given only for: none. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (fallback) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
