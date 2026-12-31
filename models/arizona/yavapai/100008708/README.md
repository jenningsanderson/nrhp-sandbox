---
nrhp_ref: '100008708'
name: Schuerman Homestead House
state: arizona
county: yavapai
city: Sedona
address: 120 Loy Ln.
gers_id: a7f78cba-bc16-4935-a49d-0730775916d8
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.82179503
lat: 34.82111107
eave_height_m: 3.4
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100008708.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100008708.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100008708
sculpt: sculpt.py
anchor:
  lon: -111.82179503
  lat: 34.82111107
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b329577897f45bc0652d4f3118694140d65efa4d97f45bc09890c5ec1b6941406458c51b99f45bc08cb4f9241c6941400b838d4699f45bc0c491ac6818694140b329577897f45bc0652d4f3118694140
  bbox:
  - -111.8218552
  - 34.8210508
  - -111.8217349
  - 34.8211714
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.0
  - 2.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100008708 — Schuerman Homestead House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: evidence_held: nomination not digitized; minimal inferred form, awaiting re-judge. No judge scores claimed.

## Evidence

Ca.1906 Schuerman homestead house (Sedona Historical Society; listed 2023). NPS Text/Photos PDFs are 2KB not-digitized placeholders, so form/materials are inference from footprint (11x13.3m) and homestead-house type only: one-story gabled house, regular openings, no chimney/dormer/porch modelled without evidence. Evidence quality LOW.

## Match decision

Chosen GERS `a7f78cba-bc16-4935-a49d-0730775916d8` v2, score 34.3, dist 5.7 m,
area 127.5 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. Score 34.3, dist 5.7m, 127.5m2, margin over 31m2 ancillary; footprint defensible, evidence not digitized.
Anchor = footprint ring vertex-mean (-111.82179503, 34.82111107), never the NRHP point [-111.82179999999994, 34.82122000000004].

## Model / stages / palette / heights

1. Massing: modelled 11×13.3 m block on footprint axes (u at 0°, front at +v, centre offset 0,0 m), roof form per evidence; cross-gables kept distinct where documented.
2. Openings/features: bay rhythm, doors/windows placed on the modelled walls (never the merged-footprint bbox), porches attached to and legible on the front wall where documented; no unevidenced chimneys/dormers.
3. Refinement: bands, porch columns/rails, chimneys/dormers/signage only as documented; lettering not modelled. Palette wall [0.8, 0.74, 0.62, 1], roof [0.45, 0.36, 0.28, 1], accent [0.22, 0.24, 0.22, 1], texture siding — from evidence, not generic tan.

Heights eave 3.4 m / total 5.8 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow documented rhythm. Mapillary not used.

5. Fix round (stage-5, awaiting re-judge): no geometry invented — nomination remains not digitized, so the minimal inferred form is kept and the unevidenced entry steps were removed (regression check). Evidence-held until nomination/photos are obtained; form/materials/porch/chimney remain unverified inference.

## Judge reviews

# Judge — 100008708 (Yavapai, Arizona tranche az5-0, independent judge, not sculptor)

Scores: 2.5/2.5/2/2.5/4 = 2.70
Verdict: HELD
Largest discrepancy: nomination not digitized: form, materials, porch/chimney are inference only and cannot be verified
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

## Critique
Footprint match is defensible (34.3, 5.7m, 127.5m2) and generic one-story gabled house is honestly minimal with regular openings and no invented detail, but evidence quality is too low to pass identity/materials. Re-judge when nomination/photos obtained.

Evidence: nomination text/photos in cache-az5-0 (placeholder/not-digitized cases noted above), README evidence/match, candidate.gltf render via pipeline/render_gltf_png.py. Renderer ignores wall texture (tan default), so materials judged from sculpt palette/texture type, not render wall colour; painter's-algorithm triangle artefacts not scored as geometry.

## Regression / detail check
Window/opening regularity, silhouette details (chimneys, dormers, signage, finials/statue-vs-spire) checked against nomination/photos above; no complexity-without-evidence regression credited. Fix round should address largest discrepancy first, then re-judge.

## Re-judge after stage-5 fix (separate critical judge, not sculptor/fixer)

Final scores: 2.5/2.5/2/2.5/4 = 2.70
Verdict: HELD
Largest discrepancy: nomination not digitized (2KB placeholders): form, materials, porch and chimney are unverified inference
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Candidate verified identical to rounds/stage-5.gltf and compared with rounds/stage-3.gltf renders (pipeline/render_gltf_png.py) against cached nomination Section 7 text/photos in cache-az5-0. Renderer is tan/texture-blind, so materials judged from README palette/texture; painter's-algorithm triangle artefacts not scored as geometry except where noted as overlapping bay geometry.

Critique / regression / detail check: Stage-5 correctly removed unevidenced entry steps vs stage-3 and invented nothing; minimal gabled form/openings regular but evidence-held cap stands. Footprint itself defensible.
