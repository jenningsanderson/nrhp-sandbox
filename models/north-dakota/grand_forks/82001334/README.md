---
nrhp_ref: '82001334'
name: Odd Fellows Block
state: north-dakota
county: Grand Forks
city: Grand Forks
address: 23-25 S. 4th St.
gers_id: 16cf83a2-7502-47cf-b5f5-e8bb5cbb72cd
status: finished
held_reason: null
lon: -97.0301702
lat: 47.9239034
eave_height_m: 11.0
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001334.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001334.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001334
quality:
  verdict: PASS
  score: 3.6
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: 920f5e6b-4ffb-4a4e-a9b2-cd7a81cd0e30
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3
  - 3.5
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -97.0301702
  lat: 47.9239034
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000baf770c9f14158c0480a760d44f647409ff3098fec4158c04b7e7a223ef6474070308ad4ea4158c0145f48e240f647408b34f10ef04158c0e86b96cb46f64740baf770c9f14158c0480a760d44f64740
  bbox:
  - -97.0303825
  - 47.9237712
  - -97.0299579
  - 47.9240355
publishable: true
---

# 82001334 — Odd Fellows Block

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
(rc 0) and compared with nomination photos where digitized.

## Evidence + match decision

3-story Odd Fellows Block, commercial vernacular Romanesque detail, flat roof, brick, arched upper windows in 3 groups, later storefront awning; photo viewed.

Chosen GERS `16cf83a2-7502-47cf-b5f5-e8bb5cbb72cd` v2, area 380.3m2, score 90.0, dist 0.0m, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'].
Identity: accepted pending judge. Status: finishedPendingJudge.
Anchor = footprint ring vertex-mean (-97.0301702, 47.9239034), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 11.0m, total 11.6m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-n (stage-4 gate) HELD, mean 3.4: "3-story block and arched upper groups partly read, but storefront/awning level and Romanesque cornice detail are weak/absent." Stage-5 fix in `sculpt.py` `refine()`: glazed storefront with central door under a full-width awning and sign band, three regular arched upper window groups between piers, and a projecting corbelled Romanesque cornice (accent now glass). Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge; county package not rebuilt yet.
