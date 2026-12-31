---
nrhp_ref: '82001339'
name: Stratford Building
state: north-dakota
county: Grand Forks
city: Grand Forks
address: 311 DeMers Ave.
gers_id: ea84da09-1d8e-4c51-bf9f-a89c3029cc79
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Rusticated stone
  ground floor and arched entries do not read; front grouped windows overlap the older arched openings.
lon: -97.030885
lat: 47.92462032
eave_height_m: 11.0
total_height_m: 11.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001339.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001339.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001339
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Rusticated stone
    ground floor and arched entries do not read; front grouped windows overlap the older arched openings.
  sculptor_agent: 920f5e6b-4ffb-4a4e-a9b2-cd7a81cd0e30
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 2.5
  - 3.5
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -97.030885
  lat: 47.92462032
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006ca521f4fd4158c00d18247d5af647405d07bdedf84158c063e6a7dd54f6474082d20616f64158c0435f306e59f6474091706b1cfb4158c058d1d50c5ff647406ca521f4fd4158c00d18247d5af64740
  bbox:
  - -97.0311251
  - 47.9244649
  - -97.0306449
  - 47.9247757
publishable: false
---

# 82001339 — Stratford Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
(rc 0) and compared with nomination photos where digitized.

## Evidence + match decision

3-story Stratford Building vernacular/Craftsman commercial, brick and tile brick, flat roof, front 3 bays, rusticated stone ground floor arched entries; photo viewed.

Chosen GERS `ea84da09-1d8e-4c51-bf9f-a89c3029cc79` v1, area 602.1m2, score 90.0, dist 0.0m, sources ['OpenStreetMap'], evidence ['point-in-footprint', 'dist 0.0m'].
Identity: accepted pending judge. Status: finishedPendingJudge.
Anchor = footprint ring vertex-mean (-97.030885, 47.92462032), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 11.0m, total 11.7m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-n (stage-4 gate) HELD, mean 3.1: "Cube-like 3-story block; rusticated stone ground floor, arched entries and 3-bay front do not read." Stage-5 fix in `sculpt.py` `refine()`: rusticated stone ground floor with scored joints and three arched entries under awnings, regular rectangular sash above on the side and 3-bay end, and projecting cornice (accent now glass). Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge; county package not rebuilt yet.
