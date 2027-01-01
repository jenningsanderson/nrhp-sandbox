---
nrhp_ref: '74001654'
name: Lane Cabin
state: oklahoma
county: beaver
city: Beaver City
address: Main St. and Ave. C
gers_id: 9fadb70c-af4c-4438-b01a-2979ecb1b1a2
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; below judge pass bar (mean 3.0, verdict HELD); ships with quality
  noted, iteration continues; awaiting judge; identity_held size-reassigned, nearest
  rejected
lon: -100.51801022
lat: 36.817517
eave_height_m: 2.4
total_height_m: 4.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001654.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001654.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001654
sculpt: sculpt.py
anchor:
  lon: -100.51801022
  lat: 36.817517
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e003858b262159c0e162450da6684240751ce49a272159c00ae2f20ea668424069fbfc9c272159c0ad8905bea26842409f42098e262159c0830a58bca2684240e003858b262159c0e162450da6684240
  bbox:
  - -100.5180428
  - 36.8174663
  - -100.5179776
  - 36.8175677
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues; below judge pass bar (mean 3.0, verdict HELD); ships with
    quality noted, iteration continues; awaiting judge; identity_held size-reassigned,
    nearest rejected
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 74001654 — Lane Cabin

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1880 sod house, original outside 20 ft E-W x 30 ft N-S, side walls 7 ft, gable comb 14 ft; two frame rooms added east, roof extended over original, cement stucco inside/out, darker stucco over sod north gable; photo: long stucco gabled block, door + two windows long side, exposed log-like corner stacks.

## Match decision

Chosen GERS `9fadb70c-af4c-4438-b01a-2979ecb1b1a2` v2, score 35.5, dist 4.5 m,
area 64.5 m², sources OpenStreetMap, Microsoft ML Buildings.
nearest 21.7 m2 (3.9x5.7) rejected as shed/outbuilding; chosen 64.5 m2 5.8x11.2 m score 35.5 dist 4.5 fits 20 ft width + 30 ft sod house + east addition length; identity_held reassigned by size.
Anchor = footprint ring vertex-mean (-100.51801022, 36.81751700), never the NRHP point
(-100.51792697399998, 36.81751747800007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 5.8×11.2 m block (centre offset 0.0,0.0 m from anchor), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/belfry/towers/steps as documented; lettering not modelled.
5. Judge fix (stage 5): Stage 5 fix: undocumented chimney removed; exposed log-like corner stacks added at all corners; darker stucco differentiated on sod/north gable end; east door/window spacing uncrowded.

Heights eave 2.4 m / total 4.3 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 74001654 Lane Cabin
Independent judge (separate from sculptor, tranche ok1-2). Evidence: cache-ok1-2 nomination Text Section 7 + Photos; candidate.gltf rendered with pipeline/render_gltf_png.py (painter-sort occlusion discounted where sculpt.py coding was checked).
Scores: 4/3/2/3/3 = 3.0
Verdict: HELD
Largest discrepancy: prominent chimney is undocumented in the nomination evidence and the exposed log-like corner stacks visible in the photo are absent.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Long stucco gabled block at documented sod-house width/length-plus-addition, low eaves and ~14 ft comb, door and windows on the long side, matches photo massing and the size-reassigned footprint. East elevation crowds door against windows, darker stucco over the sod portion/north gable is not differentiated, and identity remains held (nearest shed-like footprint rejected by size).
Regression/detail check: Openings mostly regular but crowded at the door; chimney is a spurious silhouette element, no dormers/spire/signage.
