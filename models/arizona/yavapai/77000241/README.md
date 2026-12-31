---
nrhp_ref: '77000241'
name: Yavapai County Courthouse
state: arizona
county: yavapai
city: Prescott
address: Courthouse Sq.
gers_id: 1dd32777-bfad-4a27-b822-de61ece8e2ae
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.46944593
lat: 34.54091918
eave_height_m: 13.5
total_height_m: 16.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000241.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000241.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000241
sculpt: sculpt.py
anchor:
  lon: -112.46944593
  lat: 34.54091918
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a0000004dba2d910b1e5cc0ef7cf5a74345414082ad122c0e1e5cc0baf369ba4345414022a5d93c0e1e5cc0f266c3503d4541404c3b90500e1e5cc0387469b2354541400c3ecdc90b1e5cc002bdcba0354541407e479e35091e5cc03846578e3545414013f06b24091e5cc0b235b6323c454140cc12f81e091e5cc02e37bd303e454140b4b92011091e5cc0bac55796434541404dba2d910b1e5cc0ef7cf5a743454140
  bbox:
  - -112.4696237
  - 34.5406969
  - -112.4693034
  - 34.5411294
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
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

# 77000241 — Yavapai County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting re-judge; text not digitized, photos+secondary description. No judge scores claimed.

## Evidence

1916-18 Classical Revival courthouse, granite/terra-cotta clad, four monumental temple-front facades with Doric columns on rusticated base, broad grand staircases, pediments on long east/west elevations, entablature with central clock, regular tall windows, copper-toned roof behind parapet. Text not digitized; Photos entrance+statue viewed, SAH Archipedia description consulted.

## Match decision

Chosen GERS `1dd32777-bfad-4a27-b822-de61ece8e2ae` v3, score 66.3, dist 13.7 m,
area 1352.8 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. Named exact match score 66.3, 1352.8m2 (90x150ft=1254m2 plus porticos), clear margin.
Anchor = footprint ring vertex-mean (-112.46944593, 34.54091918), never the NRHP point [-112.46916145399996, 34.540783815000054].

## Model / stages / palette / heights

1. Massing: modelled 44×27 m block on footprint axes (u at 90°, front at +v, centre offset 0,0 m), roof form per evidence; cross-gables kept distinct where documented.
2. Openings/features: bay rhythm, doors/windows placed on the modelled walls (never the merged-footprint bbox), porches attached to and legible on the front wall where documented; no unevidenced chimneys/dormers.
3. Refinement: bands, porch columns/rails, chimneys/dormers/signage only as documented; lettering not modelled. Palette wall [0.62, 0.64, 0.66, 1], roof [0.38, 0.44, 0.46, 1], accent [0.2, 0.24, 0.28, 1], texture stone — from evidence, not generic tan.

Heights eave 13.5 m / total 16.5 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow documented rhythm. Mapillary not used.

5. Fix round (stage-5, awaiting re-judge): temple-front porticos, pediments and grand staircases now on all four facades, entablature clocks enlarged on both pediments, two-floor Doric bay rhythm and doors on the long side facades. Statue correctly not modelled as spire/finial.

## Judge reviews

# Judge — 77000241 (Yavapai, Arizona tranche az5-0, independent judge, not sculptor)

Scores: 3.5/3/3/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: only one temple-front portico legible; pediments, entablature clock, grand stairs and four-facade Doric rhythm under-modelled
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

## Critique
Monumental granite block, columns, parapet and copper-toned inset roof approximate courthouse; named footprint size fits 90x150ft plus porticos. Windows sparse/irregular in render, statue correctly not modelled as spire/finial.

Evidence: nomination text/photos in cache-az5-0 (placeholder/not-digitized cases noted above), README evidence/match, candidate.gltf render via pipeline/render_gltf_png.py. Renderer ignores wall texture (tan default), so materials judged from sculpt palette/texture type, not render wall colour; painter's-algorithm triangle artefacts not scored as geometry.

## Regression / detail check
Window/opening regularity, silhouette details (chimneys, dormers, signage, finials/statue-vs-spire) checked against nomination/photos above; no complexity-without-evidence regression credited. Fix round should address largest discrepancy first, then re-judge.

## Re-judge after stage-5 fix (separate critical judge, not sculptor/fixer)

Final scores: 3/3.5/3/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: four porticos present but pediments and entablature clocks absent/illegible; entablature overhangs columns unsupported and roof reads as flat slab
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Candidate verified identical to rounds/stage-5.gltf and compared with rounds/stage-3.gltf renders (pipeline/render_gltf_png.py) against cached nomination Section 7 text/photos in cache-az5-0. Renderer is tan/texture-blind, so materials judged from README palette/texture; painter's-algorithm triangle artefacts not scored as geometry except where noted as overlapping bay geometry.

Critique / regression / detail check: All-facade porticos/stairs and two-floor Doric rhythm improve stage-3, windows regular; statue correctly not modelled as spire/finial. Silhouette detail (pediment/clock) remains the gap.
