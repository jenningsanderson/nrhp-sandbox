---
nrhp_ref: '83004062'
name: Cass County Courthouse
state: north-dakota
county: Cass
city: Fargo
address: 211 S. 9th St.
gers_id: 6fd5e1ee-3aac-45ca-8f95-03c03b7e08d8
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Corner towers/entry
  improved, but central French Second Empire clock tower still reduced to small cupola on pyramid roof
  vs NPS photo.
lon: -96.7934426
lat: 46.87207694
eave_height_m: 13.0
total_height_m: 25.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004062.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004062.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004062
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Corner towers/entry
    improved, but central French Second Empire clock tower still reduced to small cupola on pyramid roof
    vs NPS photo.
  sculptor_agent: f9b92124-4504-4729-a0e4-e070142d96bf
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3.5
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -96.7934426
  lat: 46.87207694
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000600000089c855d1c43258c0ff678302a56f4740283b472ec93258c00525bb88a56f4740e0e70995c93258c04f0306499f6f47400aacd2ccc93258c0feb4f6e39b6f47406b39e16fc53258c0f8f7be5d9b6f474089c855d1c43258c0ff678302a56f4740
  bbox:
  - -96.7935669
  - 46.8719289
  - -96.7932628
  - 46.8722392
publishable: false
---

# 83004062 — Cass County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

1904-06 courthouse: 3 stories incl raised basement, Port Wing brown sandstone, rusticated foundation, belt courses, Renaissance Revival, modified hipped roof, projecting corner towers, central French Second Empire clock tower, pedimented entrance with Ionic granite columns and Palladian arch; photo viewed.

Chosen GERS `6fd5e1ee-3aac-45ca-8f95-03c03b7e08d8` v1, area 669.3m2, sources ['OpenStreetMap'].
Identity: certain: point-in named Cass County Courthouse footprint, score 115. Status: finished pending judge.
Anchor = footprint ring vertex-mean (-96.7934426, 46.87207694), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 13.0m, total 25.0m. Front face: E.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-l (stage-4 gate) HELD, mean 3.2: "Central French Second Empire clock tower reduced to tiny cupola; projecting corner towers and pedimented Ionic entrance weak." Stage-5 fix in `sculpt.py` `refine()`: enlarged central clock tower with four clock discs, projecting corner towers with conical caps, pedimented Ionic entry with capitals/entablature, and belt courses. Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge.
