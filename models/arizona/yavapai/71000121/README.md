---
nrhp_ref: '71000121'
name: Old Governor's Mansion
state: arizona
county: yavapai
city: Prescott
address: 400 block of W. Gurley
gers_id: d33c6123-31da-4e3b-bcd5-ab3f1b78d162
overture_version: 2
status: finished
held_reason: null
lon: -112.4738528
lat: 34.54148105
eave_height_m: 3.6
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000121.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000121.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000121
sculpt: sculpt.py
anchor:
  lon: -112.4738528
  lat: 34.54148105
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b28cc34f521e5cc02c62d8614c4541406b813d26521e5cc0a6e1a5e5514541406902a0e5541e5cc02fc5b01e52454140b10d260f551e5cc0b545e39a4c454140b28cc34f521e5cc02c62d8614c454140
  bbox:
  - -112.4739416
  - 34.5413935
  - -112.473764
  - 34.5415686
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 71000121 — Old Governor's Mansion

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting judge; porch/dormer placement from photos. No judge scores claimed.

## Evidence

Old Governor's Mansion: long one-story log house, low gable/shake roof, large stone chimney + later smaller chimney, west late-1800s addition, east entry porch with second-story dormer room above, small regular windows/doors along south rear wall, gun port noted. Photos south/west + east entry viewed; old form text OCR poor.

## Match decision

Chosen GERS `d33c6123-31da-4e3b-bcd5-ab3f1b78d162` v2, score 90.0, dist 0.0 m,
area 286.8 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. Score 90 point-in-footprint 286.8m2; modelled long log block on footprint axes, identity held for addition/porch placement.
Anchor = footprint ring vertex-mean (-112.47385280, 34.54148105), never the NRHP point [-112.47378179199995, 34.54140443000006].

## Model / stages / palette / heights

1. Massing: modelled 18.6×14.4 m block on footprint axes (u at 90°, front at +v, centre offset 0,0 m), roof form per evidence; cross-gables kept distinct where documented.
2. Openings/features: bay rhythm, doors/windows placed on the modelled walls (never the merged-footprint bbox), porches attached to and legible on the front wall where documented; no unevidenced chimneys/dormers.
3. Refinement: bands, porch columns/rails, chimneys/dormers/signage only as documented; lettering not modelled. Palette wall [0.42, 0.3, 0.2, 1], roof [0.36, 0.28, 0.2, 1], accent [0.18, 0.16, 0.14, 1], texture log — from evidence, not generic tan.

Heights eave 3.6 m / total 6.2 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 71000121 (Yavapai, Arizona tranche az5-0, independent judge, not sculptor)

Scores: 3.5/3/3.5/4/4.5 = 3.70
Verdict: PASS
Largest discrepancy: east entry porch with dormer room above is not legible; south wall openings too sparse vs photo rhythm
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

## Critique
Long low log house, shake gable roof, large+small chimneys and dormer match photos; score-90 footprint. Log texture/palette apt. Gun port not modelled (acceptable scale). No invented ornament.

Evidence: nomination text/photos in cache-az5-0 (placeholder/not-digitized cases noted above), README evidence/match, candidate.gltf render via pipeline/render_gltf_png.py. Renderer ignores wall texture (tan default), so materials judged from sculpt palette/texture type, not render wall colour; painter's-algorithm triangle artefacts not scored as geometry.

## Regression / detail check
Window/opening regularity, silhouette details (chimneys, dormers, signage, finials/statue-vs-spire) checked against nomination/photos above; no complexity-without-evidence regression credited. Fix round should address largest discrepancy first, then re-judge.
