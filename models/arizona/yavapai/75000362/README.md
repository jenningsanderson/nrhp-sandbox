---
nrhp_ref: '75000362'
name: Clear Creek Church
state: arizona
county: yavapai
city: Camp Verde
address: 3.5 mi. SE of Camp Verde
gers_id: 369ba232-e965-47e0-b878-4753acba68dd
overture_version: 1
status: held
held_reason: 'identity_held: assumptive nearest <=25m, awaiting judge'
lon: -111.82904723
lat: 34.5250301
eave_height_m: 4.4
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75000362.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75000362.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75000362
sculpt: sculpt.py
anchor:
  lon: -111.82904723
  lat: 34.5250301
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004c5299620ef55bc0bb8097193643414087f1e4e40ff55bc01a89d008364341401079cbd50ff55bc0ab69cd45324341400b7a14530ef55bc04b619456324341404c5299620ef55bc0bb80971936434140
  bbox:
  - -111.8290951
  - 34.5249717
  - -111.8289993
  - 34.5250885
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.0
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

# 75000362 — Clear Creek Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: identity_held: assumptive nearest <=25m, awaiting judge. No judge scores claimed.

## Evidence

Clear Creek Church: tall one-story random-ashlar limestone church/school, steep front-gable shingle roof, central front door with tall window above and small gable window, five tall narrow side windows, stone foundation. Photos front+side viewed.

## Match decision

Chosen GERS `369ba232-e965-47e0-b878-4753acba68dd` v1, score 19.7, dist 20.3 m,
area 107.3 m², sources ['OpenStreetMap']. Only plausible candidate 107.3m2 at 20.3m (next 350m+), size/orientation fit church plan; identity_held assumptive.
Anchor = footprint ring vertex-mean (-111.82904723, 34.52503010), never the NRHP point [-111.82878119399999, 34.525074191000044].

## Model / stages / palette / heights

1. Massing: modelled 8.8×12.9 m block on footprint axes (u at 0°, front at +v, centre offset 0,0 m), roof form per evidence; cross-gables kept distinct where documented.
2. Openings/features: bay rhythm, doors/windows placed on the modelled walls (never the merged-footprint bbox), porches attached to and legible on the front wall where documented; no unevidenced chimneys/dormers.
3. Refinement: bands, porch columns/rails, chimneys/dormers/signage only as documented; lettering not modelled. Palette wall [0.82, 0.76, 0.64, 1], roof [0.48, 0.42, 0.36, 1], accent [0.2, 0.2, 0.18, 1], texture stone — from evidence, not generic tan.

Heights eave 4.4 m / total 7.4 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 75000362 (Yavapai, Arizona tranche az5-0, independent judge, not sculptor)

Scores: 4/3.5/3/4/3.5 = 3.60
Verdict: PASS
Largest discrepancy: five tall narrow side windows reduced/sparse in render; front door+tall window+gable window on far gable
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

## Critique
Steep front-gable random-ashlar limestone church mass and stone palette match front/side photos; only plausible footprint and size fits. Window regularity preserved; count/rhythm on long wall needs strengthening.

Evidence: nomination text/photos in cache-az5-0 (placeholder/not-digitized cases noted above), README evidence/match, candidate.gltf render via pipeline/render_gltf_png.py. Renderer ignores wall texture (tan default), so materials judged from sculpt palette/texture type, not render wall colour; painter's-algorithm triangle artefacts not scored as geometry.

## Regression / detail check
Window/opening regularity, silhouette details (chimneys, dormers, signage, finials/statue-vs-spire) checked against nomination/photos above; no complexity-without-evidence regression credited. Fix round should address largest discrepancy first, then re-judge.
