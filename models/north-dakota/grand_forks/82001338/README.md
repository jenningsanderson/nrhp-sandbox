---
nrhp_ref: '82001338'
name: St. John's Block Commercial Exchange
state: north-dakota
county: Grand Forks
city: Grand Forks
address: 2 N. 3rd St.
gers_id: be6fd2ce-212f-486c-b6b3-6bfef57ad371
status: finished
held_reason: null
lon: -97.0304705
lat: 47.925668
eave_height_m: 17.0
total_height_m: 17.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001338.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001338.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001338
quality:
  verdict: PASS
  score: 3.7
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: 920f5e6b-4ffb-4a4e-a9b2-cd7a81cd0e30
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4
  - 3
  - 3.5
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -97.0304705
  lat: 47.925668
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000025abc722f24158c0ce9a690c84f64740751b79c5f84158c0683c11c479f64740dcc47f70f44158c0350de59f74f64740b0726891ed4158c0e30396b77ef6474025abc722f24158c0ce9a690c84f64740
  bbox:
  - -97.0308088
  - 47.9254341
  - -97.030125
  - 47.9259048
publishable: true
---

# 82001338 — St. John's Block Commercial Exchange

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
(rc 0) and compared with nomination photos where digitized.

## Evidence + match decision

5-story Richardsonian Romanesque St John's Block, sandstone first story brick upper, flat roof, regular punched windows, ghost sign on side; photo viewed.

Chosen GERS `be6fd2ce-212f-486c-b6b3-6bfef57ad371` v1, area 1248.7m2, score 105.0, dist 0.0m, sources ['OpenStreetMap'], evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.60 'St. John's Block'"].
Identity: accepted pending judge. Status: finishedPendingJudge.
Anchor = footprint ring vertex-mean (-97.0304705, 47.925668), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 17.0m, total 17.8m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-n (stage-4 gate) HELD, mean 3.0: "5-story block reads low/long; sandstone first story, ghost sign and Richardsonian detail absent, windows small arched X." Stage-5 fix in `sculpt.py` `refine()`: rusticated sandstone first story with arched openings, four upper floors of larger regular punched rectangular windows on the long side and end, ghost-sign panel on the end wall, and projecting cornice (accent now glass). Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge; county package not rebuilt yet.
