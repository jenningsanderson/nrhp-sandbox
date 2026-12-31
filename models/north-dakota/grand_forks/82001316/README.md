---
nrhp_ref: '82001316'
name: Building at 205 DeMers Ave.
state: north-dakota
county: Grand Forks
city: Grand Forks
address: 205 DeMers Ave.
gers_id: be6fd2ce-212f-486c-b6b3-6bfef57ad371
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Storefront front
  added in geometry; 25x50ft building still strip of merged St. John's Block footprint.
lon: -97.0304705
lat: 47.925668
eave_height_m: 10.0
total_height_m: 10.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001316.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001316.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001316
quality:
  verdict: HELD
  score: 2.8
  footprint_fit: 2
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Storefront front
    added in geometry; 25x50ft building still strip of merged St. John's Block footprint.
  sculptor_agent: tranche-m
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3
  - 2
sculpt: sculpt.py
anchor:
  lon: -97.0304705
  lat: 47.925668
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000025abc722f24158c0ce9a690c84f64740751b79c5f84158c0683c11c479f64740dcc47f70f44158c0350de59f74f64740b0726891ed4158c0e30396b77ef6474025abc722f24158c0ce9a690c84f64740
  bbox:
  - -97.0308088
  - 47.9254341
  - -97.030125
  - 47.9259048
publishable: false
---

# 82001316 — Building at 205 DeMers Ave.

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Building at 205 DeMers Ave.: 3-story flat-roofed rectangular brick commercial structure, north main facade; text read, Photos placeholder.

Chosen GERS `be6fd2ce-212f-486c-b6b3-6bfef57ad371` v1, area 1248.7m2, sources ['OpenStreetMap'].
Identity: held merged: named St. John's Block 1248.7m2 at 32.1m contains the 25x50ft lot; strip interpreted. Status: held pending judge — merged St. John's Block footprint; 25x50ft building interpreted as strip.
Anchor = footprint ring vertex-mean (-97.0304705000, 47.9256680000), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 10.0m, total 10.7m. Principal footprint frame 47.27 degrees.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-m (stage-4 gate) HELD, mean 2.4: "25x50ft building as strip of merged St. John's Block; north main facade/storefront absent; Photos placeholder." Stage-5 fix in `sculpt.py` `refine()`: north main facade with 3-bay storefront, awning, sign band, pilasters, regular upper sash and cornice (merged strip identity still flagged). Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge; county package not rebuilt yet.
