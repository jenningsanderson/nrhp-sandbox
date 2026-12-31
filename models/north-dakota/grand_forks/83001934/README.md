---
nrhp_ref: '83001934'
name: Edgar Building
state: north-dakota
county: Grand Forks
city: Grand Forks
address: 314 Kittson Ave.
gers_id: d6028010-2e9e-446d-8b5c-48cb65ffa8ab
status: finished
held_reason: null
lon: -97.02987988
lat: 47.92412468
eave_height_m: 7.5
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001934.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001934.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001934
quality:
  verdict: PASS
  score: 3.6
  footprint_fit: 4
  held_reason: null
  sculptor_agent: 920f5e6b-4ffb-4a4e-a9b2-cd7a81cd0e30
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4
sculpt: sculpt.py
anchor:
  lon: -97.02987988
  lat: 47.92412468
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000042f4498ec4158c0ebba01b04bf647403c6e5397e74158c0dc4d4b0746f6474060788082e64158c08272dbbe47f647405ed90583eb4158c0269f68684df64740042f4498ec4158c0ebba01b04bf64740
  bbox:
  - -97.0300656
  - 47.9240121
  - -97.0296942
  - 47.9242373
publishable: true
---

# 83001934 — Edgar Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
(rc 0) and compared with nomination photos where digitized.

## Evidence + match decision

2-story Art Deco Edgar Building brick flat roof, zigzag stone ornament, central large upper window, storefront sign band; photo viewed.

Chosen GERS `d6028010-2e9e-446d-8b5c-48cb65ffa8ab` v2, area 227.8m2, score 37.6, dist 2.4m, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 2.4m'].
Identity: accepted pending judge. Status: finishedPendingJudge.
Anchor = footprint ring vertex-mean (-97.02987988, 47.92412468), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 7.5m, total 8.2m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-n (stage-4 gate) HELD, mean 2.8: "Narrow deep block with X-grid front; central large upper window, storefront/sign and Art Deco zigzag ornament absent." Stage-5 fix in `sculpt.py` `refine()`: Art Deco identity moved to the narrow front end: central large upper window, storefront with sign band, stepped zigzag stone ornament, corner piers and stepped central parapet (accent now glass). Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge; county package not rebuilt yet.
