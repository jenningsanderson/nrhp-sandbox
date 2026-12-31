---
nrhp_ref: '94000731'
name: Peaceful Valley Ranch
state: north-dakota
county: Billings
city: Medora
address: N of Medora near Little Missouri R., Theodore Roosevelt National Park
gers_id: e52fd38a-ecea-4303-a17d-40b22856df66
status: finished
held_reason: null
lon: -103.50394222
lat: 46.95877206
eave_height_m: 3.6
total_height_m: 6.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000731.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000731.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000731
quality:
  verdict: PASS
  score: 3.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: 71275a2d-ff0c-4bcc-9715-6332acd74ee6
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3.5
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -103.50394222
  lat: 46.95877206
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002788ba0f40e059c0fad0aa3bbb7a474056061f9441e059c05fded220bb7a4740731fca6141e059c0794ceec1b57a47407a41fadc3fe059c0143fc6dcb57a47402788ba0f40e059c0fad0aa3bbb7a4740
  bbox:
  - -103.5040026
  - 46.9586718
  - -103.5038979
  - 46.9588389
publishable: true
---

# 94000731 — Peaceful Valley Ranch

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Peaceful Valley Ranch: 1.5-story frame/log ranch house ca.1885, 58ft N-S by 22ft E-W, clapboard except northern log addition, enclosed porch south extending 10ft, porch east; log barn and bunkhouse are separate resources, excluded. Section 7 + Photos read/viewed 2026-12-30. Principal house only.

Chosen GERS `e52fd38a-ecea-4303-a17d-40b22856df66` v3, score 90.0, dist 0.0m,
area 129.1m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: certain: point-in-footprint score 90.0, 129.1m2, 18.1x7.1m vs house 58x22ft; complex principal building only.
Status: finished pending judge.
Anchor = footprint ring vertex-mean (-103.50394222, 46.95877206), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 3.6m, total 6.1m. Eave 3.6m 1.5 stories; gable ridge total 6.1m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Log-course bands distinguishing the north log addition, enclosed south porch with window band and shed roof, fuller regular north/south/east fenestration, east porch rails/steps. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict unchanged pending re-judge; judge scores in JUDGE.md are the stage-3 gate.
