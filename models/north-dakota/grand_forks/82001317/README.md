---
nrhp_ref: '82001317'
name: Building at 312 Kittson Ave.
state: north-dakota
county: Grand Forks
city: Grand Forks
address: 312 Kittson Ave.
gers_id: 8ee067f3-66e1-4609-a763-2609055d6e05
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Classical pilaster/entablature
  front added; generic narrow block, Hebron brick detailing thin, Photos placeholder.
lon: -97.029702075
lat: 47.924172025
eave_height_m: 7.5
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001317.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001317.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001317
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Classical pilaster/entablature
    front added; generic narrow block, Hebron brick detailing thin, Photos placeholder.
  sculptor_agent: tranche-m
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3
  - 3.5
sculpt: sculpt.py
anchor:
  lon: -97.029702075
  lat: 47.924172025
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008964236be84158c00fbff6274cf6474079a6e1a5e54158c099805f2349f6474038e801e2e44158c0f8263c574af647405acc199be74158c0f61acc704df647408964236be84158c00fbff6274cf64740
  bbox:
  - -97.0298107
  - 47.924107
  - -97.0295949
  - 47.9242383
publishable: false
---

# 82001317 — Building at 312 Kittson Ave.

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Building at 312 Kittson Ave.: 2-story commercial vernacular with classical detailing over basement, Hebron brick front/corners, stretcher bond; text read, Photos placeholder.

Chosen GERS `8ee067f3-66e1-4609-a763-2609055d6e05` v1, area 90.2m2, sources ['OpenStreetMap'].
Identity: reassigned: 90.2m2 footprint at 13.4m matches 18x50ft=83.6m2; 919/1140m2 merged blocks rejected. Status: held pending judge — reassigned by 18x50ft documented size to Rhombus Guys footprint; large merged candidates rejected.
Anchor = footprint ring vertex-mean (-97.0297020750, 47.9241720250), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 7.5m, total 8.2m. Principal footprint frame -39.99 degrees.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-m (stage-4 gate) HELD, mean 2.8: "Classical detailing/Hebron brick front absent; generic narrow block; Photos placeholder." Stage-5 fix in `sculpt.py` `refine()`: classical S front with pilasters, entablature, 4-bay storefront/upper sash, sign band and basement band. Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge; county package not rebuilt yet.
