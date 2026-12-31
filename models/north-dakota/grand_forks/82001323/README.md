---
nrhp_ref: '82001323'
name: First National Bank
state: north-dakota
county: Grand Forks
city: Grand Forks
address: 322 DeMers Ave.
gers_id: 4c864433-4100-4280-b16c-abb14e6b9e9f
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; 6-bay banking front
  added in geometry but long side elevation remains near-blank single X column; height below Overture.
lon: -97.0316378
lat: 47.924824825
eave_height_m: 17.0
total_height_m: 18.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001323.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001323.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001323
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; 6-bay banking
    front added in geometry but long side elevation remains near-blank single X column; height below Overture.
  sculptor_agent: tranche-m
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3.5
  - 3
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -97.0316378
  lat: 47.924824825
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d3ef0c64074258c096fe6f3667f647405996f9580b4258c0106157ee60f64740ce380d51054258c09c48d51b5af647404792205c014258c08d26176360f64740d3ef0c64074258c096fe6f3667f64740
  bbox:
  - -97.0319426
  - 47.9246249
  - -97.031333
  - 47.9250248
publishable: false
---

# 82001323 — First National Bank

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

First National Bank (1914-15): 5-story flat-roofed brick commercial, approx. square plan, classical detailing, granite base; text + photos viewed.

Chosen GERS `4c864433-4100-4280-b16c-abb14e6b9e9f` v2, area 1003.8m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Identity: certain: point-in footprint, score 90, 1003.8m2, Overture height 20.3m. Status: finished pending judge.
Anchor = footprint ring vertex-mean (-97.0316378000, 47.9248248250), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 17.0m, total 18.0m. Principal footprint frame -39.83 degrees.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-m (stage-4 gate) HELD, mean 2.8: "5-story bank front with tall banking-hall glazing and classical cornice absent; near-blank slab." Stage-5 fix in `sculpt.py` `refine()`: 6-bay S bank front with tall arched banking-hall glazing, pilasters, regular upper-floor sash, granite base, belt course and classical cornice. Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge; county package not rebuilt yet.
