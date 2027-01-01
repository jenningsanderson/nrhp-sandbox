---
nrhp_ref: '13000392'
name: Mager Mortgage Company Building
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 231 NW. 10th St.
gers_id: a49ec04e-4175-4f99-bbad-c1d52a243e4a
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues; identity_held: nomination latitude 37.478401 is a 2-degree
  typo; corrected 35.478401 point falls in this footprint, size converges (23x17m
  bbox vs 68x53ft). Awaiting judge.'
lon: -97.51740822
lat: 35.4784204
eave_height_m: 4.2
total_height_m: 4.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000392.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000392.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000392
sculpt: sculpt.py
anchor:
  lon: -97.51740822
  lat: 35.4784204
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000c73c3c951d6158c02def05c13ebd4140976d4cf41e6158c0cee6ccd13ebd4140f6a397071f6158c03c399e2a3abd4140f8e0b54b1b6158c02aceac003abd4140ce4aff371b6158c0bc7bdba73ebd4140c73c3c951d6158c02def05c13ebd4140
  bbox:
  - -97.5175189
  - 35.4783326
  - -97.5172863
  - 35.4784796
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality
    noted, iteration continues; identity_held: nomination latitude 37.478401 is a
    2-degree typo; corrected 35.478401 point falls in this footprint, size converges
    (23x17m bbox vs 68x53ft). Awaiting judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 13000392 — Mager Mortgage Company Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1959 one-story Modern Movement, poured concrete + precast aggregate panels, ornamental cut-out concrete-block screen, flat roof with gravel stop/fascia, full-height aluminum glazing, 3 entry doors, 68x53ft, south main entrance on NW 10th, parking north. Photos PDF not digitized; text only.

Cache: `cache-ok7-5/13000392-Text.pdf` + `13000392-Photos.pdf` (sequential fetch, no 429).
Mapillary not used.

## Match decision

chosen GERS a49ec04e-4175-4f99-bbad-c1d52a243e4a v2, score 90.0, dist 1.0m, area 323m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['corrected-point-in-footprint (nomination lat 37.478401 is a 2-degree typo for 35.478401; lon matches)', 'size 23x17m vs nomination 68x53ft'], margin 90.0 over next candidate. identity_held: nomination latitude 37.478401 is a 2-degree typo; corrected 35.478401 point falls in this footprint, size converges (23x17m bbox vs 68x53ft). Awaiting judge.
Anchor = footprint ring vertex-mean (-97.51740822, 35.47842040), never the NRHP point
(-97.51773048799998, 37.48026618400007). Model frame u at -1.5°, model 20.7×15.7 m
centred (0.6, -1.6) in footprint frame.

## Model / stages / palette / heights

1. Massing: footprint-rooted block/prism per nomination form and roof.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented;
   lettering not modelled.

Heights eave 4.2 m / total 4.6 m from nomination
stories/dimensions and photo proportion. Wall [0.78, 0.76, 0.72, 1], roof
[0.45, 0.45, 0.44, 1], accent [0.25, 0.35, 0.38, 1], texture concrete.
Gaps/inference flagged in held_reason and evidence above; unseen elevations
follow the documented rhythm.

5. Judge fix (stage 5): eave cornice band, water-table plinth band and entry transom emphasis (secondary front articulation). Addresses judge's largest discrepancy ("identity/footprint held: nomination latitude 37.478401 is a 2-degree typo; corrected 35.478401 point falls in this footprint, size converges (23x17m bbox vs 68x53ft).") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 13000392 Mager Mortgage Company Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-5 nomination text/photo-only evidence as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3.5/3/2.5 = 2.90
Verdict: HELD
Largest discrepancy: identity/footprint held: nomination latitude 37.478401 is a 2-degree typo; corrected 35.478401 point falls in this footprint, size converges (23x17m bbox vs 68x53ft).
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1959 one-story Modern Movement, poured concrete + precast aggregate panels, ornamental cut-out concrete-block screen, flat roof with gravel stop/fascia, full-height aluminum glazing, 3 entry doors, 68x53ft, south main entrance on NW 10th, parking north. Photos PDF not digitized; text only. Model: 1. Massing: footprint-rooted block/prism per nomination form and roof. 2. Openings/features: bay rhythm, doors/windows per Section 7/photos. 3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented; lettering not modelled. Match: chosen GERS a49ec04e-4175-4f99-bbad-c1d52a243e4a v2, score 90.0, dist 1.0m, area 323m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['corrected-point-in-footprint (nomination lat 37.478401 is a 2-degree typo for 35.478401; lon matches)', 'size 23x17m vs nomination 68x53ft'], margin Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (2 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/2.5/3.5/3/2.5 = 2.90
Verdict: HELD
Largest discrepancy: identity/footprint held: nomination latitude 37.478401 is a 2-degree typo; corrected 35.478401 point falls in this footprint, size converges (23x17m bbox vs 68x53ft).
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1959 one-story Modern Movement, poured concrete + precast aggregate panels, ornamental cut-out concrete-block screen, flat roof with gravel stop/fascia, full-height aluminum glazing, 3 entry doors, 68x53ft, south main entrance on NW 10th, parking north. Photos PDF not digitized; text only. Cache: Stage-5 fix components: fallback (evidence-supported: none; unsupported/generic: fallback); triangles 652->658, bbox [21.3, 4.2, 16.9]->[21.3, 4.2, 16.9] m. Credit given only for: none. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (fallback) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
