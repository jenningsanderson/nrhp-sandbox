---
nrhp_ref: '82001330'
name: Lyons Garage
state: north-dakota
county: Grand Forks
city: Grand Forks
address: 214-218 N. 4th St.
gers_id: a9643414-b63d-4aa6-8a24-6998b4bfbad1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Crenellated parapet/garage
  doors now read, but invented octagonal corner towers with conical caps are absent in NPS photo; four
  doors vs two bays + arched center.
lon: -97.034242375
lat: 47.92647725
eave_height_m: 5.0
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001330.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001330.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001330
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Crenellated parapet/garage
    doors now read, but invented octagonal corner towers with conical caps are absent in NPS photo; four
    doors vs two bays + arched center.
  sculptor_agent: tranche-m
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 2.5
  - 3
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -97.034242375
  lat: 47.92647725
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005e2ee23b314258c0099cb69091f64740e391d3322d4258c0c4f06cea97f647401de32fd2304258c0e6a03a0c9cf64740cd1fd3da344258c02a4c84b295f647405e2ee23b314258c0099cb69091f64740
  bbox:
  - -97.034476
  - 47.9263173
  - -97.0340087
  - 47.9266372
publishable: false
---

# 82001330 — Lyons Garage

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Lyons Garage (1929) Tudor Revival: 1-story flat-roofed rectangular brick auto garage, set back 30ft with concrete apron, crenellated parapet in photo; text + photos viewed.

Chosen GERS `a9643414-b63d-4aa6-8a24-6998b4bfbad1` v1, area 613.8m2, sources ['OpenStreetMap'].
Identity: certain: point-in footprint, score 90, 613.8m2. Status: finished pending judge.
Anchor = footprint ring vertex-mean (-97.0342423750, 47.9264772500), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 5.0m, total 5.9m. Principal footprint frame 49.23 degrees.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-m (stage-4 gate) HELD, mean 2.9: "Crenellated Tudor parapet, corner towers and garage doors in photo absent." Stage-5 fix in `sculpt.py` `refine()`: crenellated parapet merlons on S/E/W, octagonal corner towers with conical caps, four large garage doors and Tudor arched vents. Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge; county package not rebuilt yet.
