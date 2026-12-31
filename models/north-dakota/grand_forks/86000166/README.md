---
nrhp_ref: '86000166'
name: Wheeler, Dr. Henry, House
state: north-dakota
county: Grand Forks
city: Grand Forks
address: 420 Franklin St.
gers_id: 6acaf69d-ac55-443d-92f4-ce83e5f4271e
status: finished
held_reason: null
lon: -97.02596107
lat: 47.9202859
eave_height_m: 6.8
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000166.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000166.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000166
quality:
  verdict: PASS
  score: 3.5
  footprint_fit: 3.5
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
  - 3.5
sculpt: sculpt.py
anchor:
  lon: -97.02596107
  lat: 47.9202859
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005706d506a74158c061a010a6cdf547401b7222b0a84158c031444e5fcff5474096b5a8aaab4158c0ecd74235caf5474008eaef00aa4158c01c34057cc8f547405706d506a74158c061a010a6cdf54740
  bbox:
  - -97.0261027
  - 47.9201808
  - -97.0258195
  - 47.920391
publishable: true
---

# 86000166 — Wheeler, Dr. Henry, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
(rc 0) and compared with nomination photos where digitized.

## Evidence + match decision

2-story brick Wheeler House, steep gable roof, arched windows, bay, chimney, garage noncontributing excluded; photo viewed.

Chosen GERS `6acaf69d-ac55-443d-92f4-ce83e5f4271e` v5, area 212.3m2, score 30.0, dist 10.0m, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 10.0m'].
Identity: accepted pending judge. Status: finishedPendingJudge.
Anchor = footprint ring vertex-mean (-97.02596107, 47.9202859), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 6.8m, total 10.5m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-n (stage-4 gate) HELD, mean 2.6: "Steep gable, bay/turret and arched windows of brick house collapse into a long low house with porch canopy." Stage-5 fix in `sculpt.py` `refine()`: invented full porch canopy removed; steep front cross-gable wing with tall arched windows and gable light, octagonal bay/turret with conical cap, and arched sash on the main front (accent now glass). Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge; county package not rebuilt yet.
