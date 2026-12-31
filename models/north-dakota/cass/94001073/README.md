---
nrhp_ref: '94001073'
name: Lindemann, Robert, House
state: north-dakota
county: Cass
city: Enderlin
address: 1.5 mi. E and 2.75 mi. N of Enderlin
gers_id: d0b45c64-ee94-4534-a3a2-a95059f6fba9
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Cross-gable, turret
  and porch improved; windows sparse X and assumptive footprint below bar.
lon: -97.57589125
lat: 46.66899875
eave_height_m: 8.0
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001073.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001073.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001073
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Cross-gable, turret
    and porch improved; windows sparse X and assumptive footprint below bar.
  sculptor_agent: f9b92124-4504-4729-a0e4-e070142d96bf
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 3.5
  - 3.5
  - 2.5
sculpt: sculpt.py
anchor:
  lon: -97.57589125
  lat: 46.66899875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000431a1538d96458c0f0e0270ea055474014967840d96458c035255987a3554740836dc493dd6458c0952d9276a35547409baf928fdd6458c07f6dfdf49f554740431a1538d96458c0f0e0270ea0554740
  bbox:
  - -97.576024
  - 46.668944
  - -97.575758
  - 46.669053
publishable: false
---

# 94001073 — Lindemann, Robert, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

1913 Lindemann House: Queen Anne cross-gabled wood house, octagonal corner turret with conical cap, wrap-around porch on paired Doric columns, cornice returns, decorative shingle turret base, 1/1 sash, three full stories; photo viewed.

Chosen GERS `d0b45c64-ee94-4534-a3a2-a95059f6fba9` v4, area 239.5m2, sources ['Microsoft ML Buildings'].
Identity: held: assumptive nearest footprint 6.4m, score 33.6 (below 34). Status: held pending judge.
Anchor = footprint ring vertex-mean (-97.57589125, 46.66899875), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 8.0m, total 12.4m. Front face: S.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-l (stage-4 gate) HELD, mean 2.9: "Cross-gabled Queen Anne complexity, cornice returns and decorative shingle turret base weak; windows sparse." Stage-5 fix in `sculpt.py` `refine()`: cross-gabled E wing roof, cornice-return blocks, decorative shingle turret base with trim rings, paired porch columns with rail, and regular upper sash. Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge.
