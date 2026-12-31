---
nrhp_ref: '78003220'
name: Clark House
state: arizona
county: yavapai
city: Prescott
address: 109 N. Pleasant
gers_id: d7292ae9-3087-4aad-a46b-a1c953429f8a
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.46417433
lat: 34.542078
eave_height_m: 6.4
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78003220.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78003220.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78003220
sculpt: sculpt.py
anchor:
  lon: -112.46417433
  lat: 34.542078
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000097033dd4b61d5cc0dbc35e286045414051d9b0a6b21d5cc0dbc35e286045414051d9b0a6b21d5cc0732ec55565454140791edc9db51d5cc0732ec55565454140791edc9db51d5cc009e066f16245414097033dd4b61d5cc009e066f16245414097033dd4b61d5cc0dbc35e2860454140
  bbox:
  - -112.464284
  - 34.541997
  - -112.464029
  - 34.542155
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78003220 — Clark House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: identity_held: merged Clark/Otis footprint; Clark modelled at south portion, awaiting re-judge. No judge scores claimed.

## Evidence

1883 Clark House: two-story wood-frame ~30x45ft, asymmetrical, two-story bay on south side, one-story bay west, L-shaped veranda wrapping southwest corner, low truncated-hip + gabled roof, clapboard with shingles in front gable. Inventory text + front/side photo viewed.

## Match decision

Chosen GERS `d7292ae9-3087-4aad-a46b-a1c953429f8a` v2, score 16.3, dist 23.7 m,
area 353.6 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. Nearest 183.6m2 is Martin/Ling (125 N Pleasant) by latitude ordering; chosen merged 353.6m2 footprint containing Clark/Otis, modelled Clark at south portion, identity_held merged/duplicate.
Anchor = footprint ring vertex-mean (-112.46417433, 34.54207800), never the NRHP point [-112.464542844, 34.54203582700006].

## Model / stages / palette / heights

1. Massing: modelled 13.7×9.1 m block on footprint axes (u at 90°, front at +v, centre offset -4,0 m), roof form per evidence; cross-gables kept distinct where documented.
2. Openings/features: bay rhythm, doors/windows placed on the modelled walls (never the merged-footprint bbox), porches attached to and legible on the front wall where documented; no unevidenced chimneys/dormers.
3. Refinement: bands, porch columns/rails, chimneys/dormers/signage only as documented; lettering not modelled. Palette wall [0.84, 0.82, 0.76, 1], roof [0.46, 0.42, 0.38, 1], accent [0.24, 0.26, 0.24, 1], texture siding — from evidence, not generic tan.

Heights eave 6.4 m / total 8.8 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow documented rhythm. Mapillary not used.

5. Fix round (stage-5, awaiting re-judge): L-shaped veranda completed with side roof and beams so columns meet the roof, two-story south bay and one-story west bay modelled proud of their walls with windows on the bay walls, shingle-clad front gable with gable window, rear rhythm added. Merged Clark/Otis footprint identity unchanged/held.

## Judge reviews

# Judge — 78003220 (Yavapai, Arizona tranche az5-0, independent judge, not sculptor)

Scores: 3/2/2.5/3.5/2 = 2.60
Verdict: HELD
Largest discrepancy: merged Clark/Otis footprint; L-shaped veranda columns detached from roof and two-story/one-story bays missing
footprintProblem: merged

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

## Critique
Truncated-hip/gabled two-story clapboard mass is plausible, but southwest veranda, south two-story bay, west bay and front-gable shingles are not legible; walls largely blank. Identity held merged/duplicate.

Evidence: nomination text/photos in cache-az5-0 (placeholder/not-digitized cases noted above), README evidence/match, candidate.gltf render via pipeline/render_gltf_png.py. Renderer ignores wall texture (tan default), so materials judged from sculpt palette/texture type, not render wall colour; painter's-algorithm triangle artefacts not scored as geometry.

## Regression / detail check
Window/opening regularity, silhouette details (chimneys, dormers, signage, finials/statue-vs-spire) checked against nomination/photos above; no complexity-without-evidence regression credited. Fix round should address largest discrepancy first, then re-judge.

## Re-judge after stage-5 fix (separate critical judge, not sculptor/fixer)

Final scores: 3/3.5/3.5/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: merged Clark/Otis footprint; two-story south and one-story west bays not legible on visible walls and veranda roof fragmented
footprintProblem: merged

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Candidate verified identical to rounds/stage-5.gltf and compared with rounds/stage-3.gltf renders (pipeline/render_gltf_png.py) against cached nomination Section 7 text/photos in cache-az5-0. Renderer is tan/texture-blind, so materials judged from README palette/texture; painter's-algorithm triangle artefacts not scored as geometry except where noted as overlapping bay geometry.

Critique / regression / detail check: L-veranda columns now meet roof/beams vs stage-3 detached columns, side windows regular, shingle gable added; bay identity still weak. No unevidenced chimney/dormer credited.
