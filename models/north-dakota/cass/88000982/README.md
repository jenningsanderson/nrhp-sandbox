---
nrhp_ref: '88000982'
name: Barrington Apartments
state: north-dakota
county: Cass
city: Fargo
address: 219 Twelfth St., S
gers_id: ca9d95eb-8b47-4043-835a-a3e4014d595c
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Brick/soldier bands/towers
  improved; long elevations still sparse-windowed vs regular apartment bay rhythm.
lon: -96.797840425
lat: 46.87213945833333
eave_height_m: 10.0
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000982.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000982.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000982
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 4
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Brick/soldier
    bands/towers improved; long elevations still sparse-windowed vs regular apartment bay rhythm.
  sculptor_agent: f9b92124-4504-4729-a0e4-e070142d96bf
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 3
  - 3.5
  - 4
sculpt: sculpt.py
anchor:
  lon: -96.797840425
  lat: 46.87213945833333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000003ab6f9da0e3358c0ca26af84a46f474034b10ae50e3358c0d07355eaa36f4740ce6f9868103358c0ca9c7818a46f47409e020583103358c0e8e96d7da26f474010d5ef1d103358c030b0d870a26f47401536035c103358c05b559ba49e6f4740098849b8103358c07fcf59b09e6f4740b6b700d9103358c0da4ea5b09c6f4740ab71db630e3358c086f425659c6f4740c9e946b30d3358c028994121a76f4740f8ee456a103358c0b6af4d74a76f474092f82697103358c0ff0b5fbaa46f47403ab6f9da0e3358c0ca26af84a46f4740
  bbox:
  - -96.7979033
  - 46.8719603
  - -96.7977112
  - 46.8722978
publishable: false
---

# 88000982 — Barrington Apartments

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Barrington Apartments: 3-story + raised basement, 116x41ft, coarse red brick Elizabethan Revival, four tower forms on east facade, soldier-course cornices/window heads, parapet, 6/6-4/4-3/1 and 12/12 windows; photo viewed.

Chosen GERS `ca9d95eb-8b47-4043-835a-a3e4014d595c` v2, area 395.8m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Identity: certain: named footprint, score 58.2, dist 6.8m. Status: finished pending judge.
Anchor = footprint ring vertex-mean (-96.797840425, 46.87213945833333), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 10.0m, total 11.6m. Front face: E.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-l (stage-4 gate) HELD, mean 3.0: "Four east tower forms and Elizabethan soldier-course detail weak; long elevations largely blank." Stage-5 fix in `sculpt.py` `refine()`: capped east tower forms with tower windows, soldier-course bands on both long elevations, and a regular 10-bay W window grid. Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge.
