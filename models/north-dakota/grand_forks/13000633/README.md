---
nrhp_ref: '13000633'
name: Hariman Sanatorium
state: north-dakota
county: Grand Forks
city: Grand Forks
address: 2002 University Ave.
gers_id: b1de6d19-9ebe-406f-8bd6-2ad38a1b3bdc
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Belt courses/raised
  basement/4-bay sash added; footprint still oversize vs documented 34x52ft plan.
lon: -97.055649375
lat: 47.92260065
eave_height_m: 9.5
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000633.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000633.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000633
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Belt courses/raised
    basement/4-bay sash added; footprint still oversize vs documented 34x52ft plan.
  sculptor_agent: tranche-m
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3.5
  - 2.5
sculpt: sculpt.py
anchor:
  lon: -97.055649375
  lat: 47.92260065
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000dfeef66a914358c0168acff819f6474098118365914358c060be068e15f64740b7369e198e4358c09c7a939515f64740c9737d1f8e4358c052465c001af64740dfeef66a914358c0168acff819f64740
  bbox:
  - -97.0557506
  - 47.9225328
  - -97.0555481
  - 47.9226685
publishable: false
---

# 13000633 — Hariman Sanatorium

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Hariman Sanatorium: 3-story rectangular tan brick (Red River Brick) with red-brick belt courses, concrete foundation/raised basement, rubber membrane roof, 34x52ft, faces south; Section 7 read, Photos placeholder.

Chosen GERS `b1de6d19-9ebe-406f-8bd6-2ad38a1b3bdc` v4, area 225.3m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Identity: assumptive: 225.3m2 at 13.8m, only building of sanatorium scale at 2002 University Ave.. Status: held pending judge — assumptive nearest 13.8m, score 26.2; footprint larger than 34x52ft documented plan.
Anchor = footprint ring vertex-mean (-97.0556493750, 47.9226006500), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 9.5m, total 10.2m. Principal footprint frame 0.38 degrees.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-m (stage-4 gate) HELD, mean 2.8: "Footprint larger than documented 34x52ft plan; red-brick belt courses/raised basement identity weak; Photos placeholder." Stage-5 fix in `sculpt.py` `refine()`: red-brick belt courses at each floor, raised-basement band, regular 4-bay x 3-story S sash and arched entry with steps (oversize footprint still flagged). Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge; county package not rebuilt yet.
