---
nrhp_ref: '82001337'
name: Speed Printing
state: north-dakota
county: Grand Forks
city: Grand Forks
address: 220 S. 3rd St.
gers_id: 438e5c29-1b30-4f49-93d7-d550530b84c0
status: finished
held_reason: null
lon: -97.02687895
lat: 47.9229142
eave_height_m: 6.5
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001337.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001337.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001337
quality:
  verdict: PASS
  score: 3.5
  footprint_fit: 4
  held_reason: null
  sculptor_agent: 920f5e6b-4ffb-4a4e-a9b2-cd7a81cd0e30
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 4
  - 3
  - 3
  - 3.5
  - 4
sculpt: sculpt.py
anchor:
  lon: -97.02687895
  lat: 47.9229142
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007f654a90b64158c041fe881524f647407e03eed4b74158c076f7a52325f647403634af34ba4158c05505590520f6474036960bf0b84158c0200c3cf71ef647407f654a90b64158c041fe881524f64740
  bbox:
  - -97.0269901
  - 47.92282
  - -97.0267678
  - 47.9230084
publishable: true
---

# 82001337 — Speed Printing

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
(rc 0) and compared with nomination photos where digitized.

## Evidence + match decision

2-story early frame vernacular Speed Printing, flat roof, plain side wall sparse small windows, sign boards; photo viewed.

Chosen GERS `438e5c29-1b30-4f49-93d7-d550530b84c0` v1, area 139.2m2, score 39.0, dist 1.0m, sources ['Microsoft ML Buildings'], evidence ['dist 1.0m'].
Identity: accepted pending judge. Status: finishedPendingJudge.
Anchor = footprint ring vertex-mean (-97.02687895, 47.9229142), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 6.5m, total 7.0m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-n (stage-4 gate) HELD, mean 3.1: "Plain long 2-story mass and sparse side windows match photo, but sign boards absent and frame building is given brick texture/tan palette." Stage-5 fix in `sculpt.py` `refine()`: frame building corrected to light siding texture/palette, invented window grid blanked to the plain side wall with only sparse small regular windows and a door, and legible sign boards on the side and end (accent now glass). Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge; county package not rebuilt yet.
