---
nrhp_ref: '93001102'
name: Welk, Ludwig and Christina, Homestead
state: north-dakota
county: Emmons
city: Strasburg
address: 2.5 NW of Strasburg
gers_id: 3ea8467f-f6c0-496f-ae14-8bbc956d4344
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Vorhausl, attic
  stair and deep-sill windows improved, but oversized steep roof still dominates the one-story house.
lon: -100.20746733333334
lat: 46.150346500000005
eave_height_m: 3.1
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001102.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001102.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001102
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 3
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Vorhausl, attic
    stair and deep-sill windows improved, but oversized steep roof still dominates the one-story house.
  sculptor_agent: a004f02e-0a0b-40c6-be3b-891f32dfb9c2
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 3
  - 3.5
  - 3
sculpt: sculpt.py
anchor:
  lon: -100.20746733333334
  lat: 46.150346500000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000dcbddc27470d59c0a4c343183f1347403bac70cb470d59c03eca880b401347404626e0d7480d59c0107a36ab3e134740111956f1460d59c0b2d991ea3b134740a1d9756f450d59c087dee2e13d13474077f86bb2460d59c01bf4a5b73f134740dcbddc27470d59c0a4c343183f134740
  bbox:
  - -100.207571
  - 46.150266
  - -100.207363
  - 46.150392
publishable: false
---

# 93001102 — Welk, Ludwig and Christina, Homestead

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination/SHPO photos where digitized.

## Evidence + match decision

1899 house facing southwest, axes generally NW-SE, three linear rooms, exterior about 29x38ft, gabled 11x11ft Vorhausl at west end of southwest front, mud-brick walls with horizontal clapboard, shake/wood-shingle gable roof, brick chimney between kitchen/living room, exterior attic stair NW end, windows mainly SW/SE, deep sills. Photos: white one-story gabled house, front vorhausl, chimney, sparse windows. Section 7 + Photos read/viewed.

Chosen GERS `3ea8467f-f6c0-496f-ae14-8bbc956d4344` v4, score 36.8, dist 33.2m,
area 113.2m2, sources ['Microsoft ML Buildings']. Identity: certain: score 36.8, polygon-overlap 1.00, house footprint 113.2m2; house only modelled, summer kitchen/outhouse/granary-garage/blacksmith shop/barn not modelled, homestead complex flagged.
Status: finished pending judge.
Anchor = footprint ring vertex-mean (-100.20746733333334, 46.150346500000005), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 3.1m, total 5.9m. Eave 3.1m one-story, ridge 5.9m from photos and 29ft width.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5

Stage-5 fix (2026-12-30; candidate = `rounds/stage-5.gltf`, rendered vs nomination text/photos): ridge lowered 5.9m to 5.05m so the roof no longer dominates the one-story house; Vorhausl enlarged toward documented 11x11ft with NW window; SW/SE window rhythm regularised with deep sills; exterior attic stair rebuilt as stepped flight with rail; brick chimney. Regression check: sparse documented openings kept sparse, no invented bays. Awaiting independent re-judge.
