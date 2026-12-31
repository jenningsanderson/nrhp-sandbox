---
nrhp_ref: 84000558
name: Unitarian Church
state: new-hampshire
county: rockingham
city: Hampton Falls
address: Exeter Rd.
gers_id: a14f34b8-f58b-4f25-bbb1-2bb69a4be65c
overture_version: 2
status: finished
lon: -70.88974616
lat: 42.93365066
eave_height_m: 6.1
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000558.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000558.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000558
sculpt: sculpt.py
anchor:
  lon: -70.88974616
  lat: 42.93365066
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d1eeeb1bf3b851c0bdbfe6c182774540a872da53f2b851c0784da3247f7745406ef0cf56efb851c0d01ca38680774540976ce11ef0b851c0168fe62384774540d1eeeb1bf3b851c0bdbfe6c182774540
  bbox:
  - -70.8898382
  - 42.9335676
  - -70.8896081
  - 42.9337201
publishable: true
held_reason: null
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000558 — Unitarian Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Rectangular 39x49ft 1-story white wood church, granite foundation, clapboard sides/rear flushboard west front, 3 tall 20/20 sash with black shutters each side, pilasters, 11ft apse projecting 4ft rear with shed roof, west facade two free-standing 13'8in columns supporting pediment/full entablature, recessed porch 4 full-width steps, two doorways flanking center 9/9 window with shutters. Photo 1 viewed.

## Match decision

Chosen named 'First Congregational Society Unitarian Church' a14f34b8 dist24.2m 196.9m2; footprint 12.8x15.6m = 42x51ft vs text 39x49ft incl porch. Assumptive identity_held (<=25m + name + dimensions converge). Chosen GERS `a14f34b8-f58b-4f25-bbb1-2bb69a4be65c` v2, score 28.9,
dist 24.2 m, area 196.9 m².
Anchor = footprint ring vertex-mean (-70.88974616, 42.93365066), never the NRHP point
(-70.88933476699998, 42.93351854500003).

## Model / stages / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 17.4°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, shutters/sign band as documented; lettering not modelled.

Heights eave 6.1 m / total 10.0 m from nomination form, story count and
photo proportion. Unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Judge review — 84000558 Unitarian Church
Judge agent: b9dd215c-4307-4040-a905-e8d665c42193
Scores: M/O/F/Mat/FP = 4/4/3/4/3 = 3.60
Final scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Three free-standing portico columns are modelled where text/photo show exactly two; remove the center column and add north-side shutters and apse windows.
footprintProblem: too-big

Rectangular white church, gable roof carried over the west portico, entablature band and porch platform read correctly.
Three tall side windows per side, two front doorways flanking a raised center window, and rear shed-roof apse all match Section 7.
Black shutters are present only on the south side; apse has no 4/4 side windows.
Footprint 15.6x12.8 m exceeds the stated 39x49 ft (11.9x14.9 m) and the apse projects beyond it, hence too-big.
Identity assumptive but convergent: named footprint at 24.2 m with matching dimensions.
