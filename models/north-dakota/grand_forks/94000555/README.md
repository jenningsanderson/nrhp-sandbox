---
nrhp_ref: '94000555'
name: Dinnie Apartments
state: north-dakota
county: Grand Forks
city: Grand Forks
address: 102--108 Fourth Ave. S
gers_id: 014a7fb5-94c8-409e-883a-109257c5e257
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Square footprint/block
  contradicts documented 34x96ft four-townhouse plan; 24.7m match.
lon: -97.02613623
lat: 47.91819122
eave_height_m: 7.5
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000555.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000555.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000555
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Square footprint/block
    contradicts documented 34x96ft four-townhouse plan; 24.7m match.
  sculptor_agent: 920f5e6b-4ffb-4a4e-a9b2-cd7a81cd0e30
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
sculpt: sculpt.py
anchor:
  lon: -97.02613623
  lat: 47.91819122
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000d79efe58ad4158c0c092509f89f547402a9d595cad4158c07fd70c1588f547406b2a8bc2ae4158c0fc54151a88f5474047c7d5c8ae4158c0ec23a6fa84f54740b3ae76b9ad4158c0036674f684f54740dd2d24bbad4158c0993ff04284f5474091ca5e00ab4158c09f44df3884f54740144d56fbaa4158c0e54691b586f54740f0a72105aa4158c0fd885fb186f547409da9c601aa4158c08b3d0f4988f547401a2433cdaa4158c0497c934b88f54740ba04f1cbaa4158c0a2934a1d89f5474084bde4daab4158c08a517c2189f54740f0fd0ddaab4158c0ae55719989f54740d79efe58ad4158c0c092509f89f54740
  bbox:
  - -97.026293
  - 47.9180976
  - -97.0260014
  - 47.9182624
publishable: false
---

# 94000555 — Dinnie Apartments

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
(rc 0) and compared with nomination photos where digitized.

## Evidence + match decision

Dinnie Apartments 2-story red brick flat roof prominent cornice 34x96ft four townhouses, full-width 1-story hipped porch gabled entrances; photo viewed. Footprint 289m2 matches 303m2 plan.

Chosen GERS `014a7fb5-94c8-409e-883a-109257c5e257` v5, area 289.0m2, score 15.3, dist 24.7m, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 24.7m'].
Identity: accepted pending judge. Status: finishedPendingJudge.
Anchor = footprint ring vertex-mean (-97.02613623, 47.91819122), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 7.5m, total 8.2m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-n (stage-4 gate) HELD, mean 2.6: "Square hipped-roof block contradicts 34x96ft flat-roof four-townhouse plan; full-width porch is a thin canopy and match is 24.7m away." Stage-5 fix in `sculpt.py` `refine()`: four townhouse divisions with piers, gabled entrances, paired regular windows per unit, full-width hipped porch on columns and prominent corbelled cornice (footprint extents vs 34x96ft plan and 24.7m match unchanged, still flagged; accent now glass). Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge; county package not rebuilt yet.
