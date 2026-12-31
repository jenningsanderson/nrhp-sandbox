---
nrhp_ref: '82001342'
name: Wright Block
state: north-dakota
county: Grand Forks
city: Grand Forks
address: 408-412 DeMers Ave.
gers_id: d7bcad09-5a24-4ab3-9dfa-9397c6bec47f
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Plain rear/side
  walls still carry a regular window grid and overlapping openings, not small upper windows over concrete-block
  lower wall.
lon: -97.03215884
lat: 47.92431868
eave_height_m: 9.0
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001342.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001342.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001342
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Plain rear/side
    walls still carry a regular window grid and overlapping openings, not small upper windows over concrete-block
    lower wall.
  sculptor_agent: 920f5e6b-4ffb-4a4e-a9b2-cd7a81cd0e30
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 2.5
  - 3
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -97.03215884
  lat: 47.92431868
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000b33a83d00b4258c0191989754ff6474024dcbf0d0c4258c031b77bb94ff64740923d42cd104258c052d7dafb54f647406711e566134258c0ee93a30051f64740ed3257610e4258c0dff8da334bf64740b33a83d00b4258c0191989754ff64740
  bbox:
  - -97.0324342
  - 47.92417
  - -97.0319711
  - 47.9244685
publishable: false
---

# 82001342 — Wright Block

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
(rc 0) and compared with nomination photos where digitized.

## Evidence + match decision

Wright Block commercial brick flat roof front 3 bays; photo shows rear/side plain walls small upper windows over concrete block lower wall.

Chosen GERS `d7bcad09-5a24-4ab3-9dfa-9397c6bec47f` v1, area 545.3m2, score 90.0, dist 0.0m, sources ['OpenStreetMap'], evidence ['point-in-footprint', 'dist 0.0m'].
Identity: accepted pending judge. Status: finishedPendingJudge.
Anchor = footprint ring vertex-mean (-97.03215884, 47.92431868), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 9.0m, total 9.6m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-n (stage-4 gate) HELD, mean 2.9: "Regular 4x3 X-window grid invented on plain rear/side walls; photo shows small upper windows over concrete-block lower wall." Stage-5 fix in `sculpt.py` `refine()`: invented regular grid blanked on the plain side/rear walls, replaced by a scored concrete-block lower wall with one row of small upper windows, 3-bay front end kept legible, and cornice (accent now glass). Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge; county package not rebuilt yet.
