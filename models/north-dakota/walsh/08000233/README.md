---
nrhp_ref: 08000233
name: District No. 70--Hoff Rural School
state: north-dakota
county: Walsh
city: Adams
address: Fire No. 6591 123rd Ave. NE (Norton Township)
gers_id: e8c4426c-0d20-4704-b29d-ca1d98cc7b51
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; White siding/corner
  trim/slim chimney improved; side still shows only two windows vs symmetrical one-room rhythm.
lon: -97.9903057
lat: 48.36919575
eave_height_m: 4.0
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000233.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000233.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000233
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; White siding/corner
    trim/slim chimney improved; side still shows only two windows vs symmetrical one-room rhythm.
  sculptor_agent: d1580424-490f-4f8c-bdc4-9753bef1d111
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3.5
  - 3
sculpt: sculpt.py
anchor:
  lon: -97.9903057
  lat: 48.36919575
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004c93ad89607f58c0ba974572432f484075b0fecf617f58c0fb58c16f432f484021b2a3cc617f58c0c17a922a402f4840f8945286607f58c080b9162d402f48404c93ad89607f58c0ba974572432f4840
  bbox:
  - -97.990345
  - 48.3691457
  - -97.9902664
  - 48.3692458
publishable: false
---

# 08000233 — District No. 70--Hoff Rural School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Hoff Rural School 1885 one-room school, rectangular gabled 1-story with attic, 27ft N-S x 19ft E-W plus 8ft south entry projection, 13.5ft ceiling, wood frame white 6in cedar lap siding, corner trim boards, symmetrical window pattern. Photos PDF is placeholder; photos embedded in Text PDF. Section 7 read.

Chosen GERS `e8c4426c-0d20-4704-b29d-ca1d98cc7b51` v4, score 23.1, dist 16.9m,
area 63.9m2, sources ['Microsoft ML Buildings']. Identity: assumptive: nearest footprint 16.9m score 23.1, size matches 27x19ft+entry; held.
Status: held pending judge. Held: assumptive nearest <=25m, held.
Anchor = footprint ring vertex-mean (-97.9903057, 48.36919575), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 4.0m, total 6.6m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5 fix (2026-12-30)

Independent judge HELD stage 3: Oversized chimney and sparse windows; symmetrical one-room school fenestration and corner trim not legible. Photos placeholder, figure in Text PDF. Stage-5 fix: slimmed oversized chimney, white corner trim boards, symmetrical three-window side rhythm, entry door and eave trim band. Regression check: existing massing/openings retained except where noted above; window rhythm and silhouette re-checked against nomination evidence. `rounds/stage-5.gltf` is hash-identical to the no-argument `candidate.gltf`. Verdict/scores unchanged pending re-judge.
