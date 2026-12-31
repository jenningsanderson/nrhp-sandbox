---
nrhp_ref: '83001933'
name: DeRemer, Joseph Bell, House
state: north-dakota
county: Grand Forks
city: Grand Forks
address: 625 Belmont Rd.
gers_id: 9adeb86b-2bf9-4d0a-8a77-e0dd28389973
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Assumptive 24.1m
  match; gambrel/porch read as long brown-roofed house, brick/stucco palette lost.
lon: -97.02841509
lat: 47.91556409
eave_height_m: 6.5
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001933.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001933.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001933
quality:
  verdict: HELD
  score: 2.8
  footprint_fit: 2
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Assumptive 24.1m
    match; gambrel/porch read as long brown-roofed house, brick/stucco palette lost.
  sculptor_agent: 920f5e6b-4ffb-4a4e-a9b2-cd7a81cd0e30
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3.5
  - 3
  - 2.5
  - 2
sculpt: sculpt.py
anchor:
  lon: -97.02841509
  lat: 47.91556409
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000eda1d865d34158c07d957cec2ef54740fbd467bdce4158c0839a6be22ef54740733678bace4158c0bdc0519731f54740a1f65b3bd14158c0cffd309d31f5474042d7193ad14158c087a757ca32f54740a0072ddad24158c06f6589ce32f54740ca86dadbd24158c0340b598231f547406403e962d34158c0c9ca2f8331f54740eda1d865d34158c07d957cec2ef54740
  bbox:
  - -97.0285277
  - 47.9154933
  - -97.0282427
  - 47.915613
publishable: false
---

# 83001933 — DeRemer, Joseph Bell, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
(rc 0) and compared with nomination photos where digitized.

## Evidence + match decision

2.5-story frame Dutch Colonial DeRemer House classical details, gambrel/gable roof, full front porch, dormers, brick/stucco originally; photo viewed.

Chosen GERS `9adeb86b-2bf9-4d0a-8a77-e0dd28389973` v4, area 223.9m2, score 15.9, dist 24.1m, sources ['Microsoft ML Buildings'], evidence ['dist 24.1m'].
Identity: held: assumptive nearest 24.1m score15.9, house-size footprint. Status: held.
Anchor = footprint ring vertex-mean (-97.02841509, 47.91556409), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 6.5m, total 10.0m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-n (stage-4 gate) HELD, mean 2.7: "Gambrel roof partly reads but full porch is a flat canopy and dormers/classical detail weak; assumptive 24.1m match." Stage-5 fix in `sculpt.py` `refine()`: large front cross-gable dormer plus two smaller dormers breaking the gambrel/gable roof, full porch rebuilt with deck, classical columns, rail and thicker roof, and larger regular sash (assumptive match unchanged; accent now glass). Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge; county package not rebuilt yet.
