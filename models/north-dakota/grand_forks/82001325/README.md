---
nrhp_ref: '82001325'
name: Grand Forks City Hall
state: north-dakota
county: Grand Forks
city: Grand Forks
address: 404 N. 2nd Ave.
gers_id: 3ee40b10-0e56-41bd-9ac3-f2109eb74bd0
status: finished
held_reason: null
lon: -97.0347375929
lat: 47.9258733714
eave_height_m: 10.0
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001325.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001325.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001325
quality:
  verdict: PASS
  score: 3.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: tranche-m
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3.5
  - 3.5
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -97.0347375929
  lat: 47.9258733714
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000927a4fe5344258c0739cdb847bf64740db4c2abf314258c0f4c473b680f64740ebf0c638354258c0b0afd06284f64740e5a6bc0c354258c0c84dc3a684f6474056174bec354258c00f56ad9685f6474067de605e364258c0dab8b4d084f64740f36cfbc33b4258c0a7ee25e88af647408d4292593d4258c0d8648d7a88f64740a5b50eb33c4258c08580d7c287f6474098e4db16404258c09f1c058882f64740ffe66ad03c4258c084296fec7ef6474082c8224d3c4258c065f61ed37ff6474059219b9a3a4258c0eff906cb7df6474042fc0d24394258c0e8305f5e80f64740927a4fe5344258c0739cdb847bf64740
  bbox:
  - -97.0351617
  - 47.9256445
  - -97.0342863
  - 47.9261141
publishable: true
---

# 82001325 — Grand Forks City Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Grand Forks City Hall (1911) Beaux Arts Classicism, 2.5 stories + raised basement, stone/brick, flat roof, 3-bay front, arched central entry; text + photos viewed.

Chosen GERS `3ee40b10-0e56-41bd-9ac3-f2109eb74bd0` v2, area 1559.4m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Identity: certain: point-in named footprint, score 115, 1559.4m2. Status: finished pending judge.
Anchor = footprint ring vertex-mean (-97.0347375929, 47.9258733714), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 10.0m, total 11.6m. Principal footprint frame -39.75 degrees.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-m (stage-4 gate) HELD, mean 3.0: "Beaux Arts 3-bay front, arched central entry and rustication absent; squat slab, portico on side." Stage-5 fix in `sculpt.py` `refine()`: Beaux Arts 3-bay S front with rusticated ground story, tall arched sash, full-height 4-column portico, arched central entry/steps and cornice (accent now glass). Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge; county package not rebuilt yet.
