---
nrhp_ref: '14000900'
name: Wells--Denbrook Architects Office Building
state: north-dakota
county: Grand Forks
city: Grand Forks
address: 1701 Cherry St.
gers_id: 0ac782c8-b94b-40cb-8a57-4f9f5b071293
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Ribbon glass/frame/porch
  now legible; varied brick/CMU and stone trim still uniform palette, roof slab oversize.
lon: -97.0344023
lat: 47.90220035
eave_height_m: 3.6
total_height_m: 4.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000900.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000900.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000900
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Ribbon glass/frame/porch
    now legible; varied brick/CMU and stone trim still uniform palette, roof slab oversize.
  sculptor_agent: tranche-m
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3.5
  - 3.5
  - 3
  - 3.5
sculpt: sculpt.py
anchor:
  lon: -97.0344023
  lat: 47.90220035
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000635e471c324258c0e5e72bed79f3474040e48810324258c03d55cf937cf34740bb55212f354258c0aec8f9ac7cf34740dfcfdf3a354258c0565b56067af34740635e471c324258c0e5e72bed79f34740
  bbox:
  - -97.0344989
  - 47.9021584
  - -97.0343057
  - 47.9022423
publishable: false
---

# 14000900 — Wells--Denbrook Architects Office Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Wells-Denbrook Architects Office (1954) Mid-Century Desert Modern, 42.5x30ft, varied brick/CMU, ribbon glass, exposed wood frame, open porch/veranda, low-slope membrane roof, stone trim; Section 7 read, Photos placeholder.

Chosen GERS `0ac782c8-b94b-40cb-8a57-4f9f5b071293` v2, area 128.1m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Identity: reassigned: 128.1m2 at 14.7m matches 118m2 documented plan; 44.8m2 at 1.9m rejected. Status: held pending judge — reassigned by documented 42.5x30ft plan; nearest 44.8m2 rejected as shed-scale.
Anchor = footprint ring vertex-mean (-97.0344023000, 47.9022003500), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 3.6m, total 4.3m. Principal footprint frame -1.33 degrees.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-m (stage-4 gate) HELD, mean 3.1: "Varied brick/CMU, exposed frame and stone trim not legible; ribbon glass/porch only partly read." Stage-5 fix in `sculpt.py` `refine()`: full S ribbon glass with exposed dark frame posts/beam, stone corner trim and enlarged open porch (accent now glass). Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge; county package not rebuilt yet.
