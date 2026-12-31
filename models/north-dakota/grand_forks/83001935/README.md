---
nrhp_ref: '83001935'
name: Finks and Gokey Block
state: north-dakota
county: Grand Forks
city: Grand Forks
address: 414-420 DeMers Ave.
gers_id: 210d67c6-a340-4aeb-86e8-4efa43580014
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; 9-bay front does
  not read (faces show 4-5 bays); storefront windows overlap on the entrance face.
lon: -97.0323781
lat: 47.92415698
eave_height_m: 8.0
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001935.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001935.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001935
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 4
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; 9-bay front does
    not read (faces show 4-5 bays); storefront windows overlap on the entrance face.
  sculptor_agent: 920f5e6b-4ffb-4a4e-a9b2-cd7a81cd0e30
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3.5
  - 4
sculpt: sculpt.py
anchor:
  lon: -97.0323781
  lat: 47.92415698
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000031e47dc1134258c0e9dca3ed4ef64740ef78ee98154258c0032be2cf4bf64740685fd449114258c0a07719b446f64740c3de1f4a0f4258c00a7ec0a849f6474031e47dc1134258c0e9dca3ed4ef64740
  bbox:
  - -97.0325682
  - 47.9240327
  - -97.0321832
  - 47.9242837
publishable: false
---

# 83001935 — Finks and Gokey Block

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
(rc 0) and compared with nomination photos where digitized.

## Evidence + match decision

2-story 19th-c commercial Finks and Gokey Block brick stone trim flat roof front 9 bays, corner entrance, storefronts; photo viewed.

Chosen GERS `210d67c6-a340-4aeb-86e8-4efa43580014` v1, area 360.3m2, score 39.3, dist 0.7m, sources ['OpenStreetMap'], evidence ['dist 0.7m'].
Identity: accepted pending judge. Status: finishedPendingJudge.
Anchor = footprint ring vertex-mean (-97.0323781, 47.92415698), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 8.0m, total 8.6m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-n (stage-4 gate) HELD, mean 2.8: "Cube-like block; 9-bay front, corner entrance and storefronts do not read, openings sparse X." Stage-5 fix in `sculpt.py` `refine()`: nine-bay front with piers, regular upper sash over glazed storefronts and sign band, corner entrance with canopy on the end wall, and corbelled cornice (accent now glass). Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge; county package not rebuilt yet.
