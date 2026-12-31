---
nrhp_ref: 07000991
name: Peeples Valley School
state: arizona
county: yavapai
city: Peeples Valley
address: 18205 US 89
gers_id: d1e84457-d3d6-40ad-aa61-9bdf10f3b021
overture_version: 1
status: held
held_reason: 'identity_held: assumptive nearest <=25m, awaiting judge'
lon: -112.72204435
lat: 34.2840698
eave_height_m: 3.3
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000991.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000991.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000991
sculpt: sculpt.py
anchor:
  lon: -112.72204435
  lat: 34.2840698
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000806b8203352e5cc01d716d4d5f2441404921dad8362e5cc07ca7b8605f244140fc5580ef362e5cc0e456f77e5924414032a0281a352e5cc08520ac6b59244140806b8203352e5cc01d716d4d5f244140
  bbox:
  - -112.722103
  - 34.2839789
  - -112.7219857
  - 34.2841607
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: 'identity_held: assumptive nearest <=25m, awaiting judge'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07000991 — Peeples Valley School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: identity_held: assumptive nearest <=25m, awaiting judge. No judge scores claimed.

## Evidence

1927 one-story woodframe school+teacherage, weatherboard/clapboard, gabled composition-shingle roofs: taller classroom block with large multi-light window band and lower attached teacherage wing, gable vent, flagpole in front. Photos 1-2 viewed.

## Match decision

Chosen GERS `d1e84457-d3d6-40ad-aa61-9bdf10f3b021` v1, score 20.3, dist 19.7 m,
area 204.3 m², sources ['OpenStreetMap']. Nearest 204m2 at 19.7m, only plausible candidate (next 293m+); size fits school+teacherage, identity_held assumptive (no road evidence in match).
Anchor = footprint ring vertex-mean (-112.72204435, 34.28406980), never the NRHP point [-112.72225850899997, 34.28427887000004].

## Model / stages / palette / heights

1. Massing: modelled 19.8×10.3 m block on footprint axes (u at -90°, front at +v, centre offset 0,0 m), roof form per evidence; cross-gables kept distinct where documented.
2. Openings/features: bay rhythm, doors/windows placed on the modelled walls (never the merged-footprint bbox), porches attached to and legible on the front wall where documented; no unevidenced chimneys/dormers.
3. Refinement: bands, porch columns/rails, chimneys/dormers/signage only as documented; lettering not modelled. Palette wall [0.88, 0.86, 0.8, 1], roof [0.55, 0.52, 0.48, 1], accent [0.2, 0.24, 0.26, 1], texture siding — from evidence, not generic tan.

Heights eave 3.3 m / total 5.4 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 07000991 (Yavapai, Arizona tranche az5-0, independent judge, not sculptor)

Scores: 4/3.5/3.5/4/3.5 = 3.70
Verdict: PASS
Largest discrepancy: classroom/teacherage height break and gable vent are subtle; roof ends read slightly hipped
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

## Critique
Long one-story weatherboard school, large multi-light classroom band, lower wing, steps and flagpole match photos well. Assumptive nearest footprint but size/orientation fit. Openings regular, no unevidenced chimney/dormer.

Evidence: nomination text/photos in cache-az5-0 (placeholder/not-digitized cases noted above), README evidence/match, candidate.gltf render via pipeline/render_gltf_png.py. Renderer ignores wall texture (tan default), so materials judged from sculpt palette/texture type, not render wall colour; painter's-algorithm triangle artefacts not scored as geometry.

## Regression / detail check
Window/opening regularity, silhouette details (chimneys, dormers, signage, finials/statue-vs-spire) checked against nomination/photos above; no complexity-without-evidence regression credited. Fix round should address largest discrepancy first, then re-judge.
