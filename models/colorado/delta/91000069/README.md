---
gers_id: 1c0e97dd-7a78-4278-adb1-df34bd199129
overture_version: '4'
footprint_problem: merged
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
eave_height_m: '7.5'
total_height_m: '13.5'
lon: '-108.06987445454546'
lat: '38.74074909090909'
anchor:
  lon: -108.06987445454546
  lat: 38.74074909090909
publishable: false
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 91000069 — First Methodist Episcopal Church of Delta

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed (east/front + SW views, parsonage beside))

Tudor Revival church of light-colored Delta brick with rock-faced sandstone five-foot foundation, tower base, coping/lintels/sills. Rectangular sanctuary with three towers on SW/SE/NE corners; steep pyramid roof, ridges ending in steep gables north/east/south, low hip over west apse. East front: bell (SE) and vestry (NE) tower doors, crenelated one-story semicircular bay between towers, large arched stained-glass windows. Bell tower corner buttresses, paired windows, stair-stepped narrow south windows. One-story Bungalow parsonage is a separate contributing building, not modelled.

## Match decision

Top candidate score 37.2 at 2.8 m, margin 20.0 over 17.2, but its 1,537 m² outline merges church, parsonage and later wings (22 vertices, 46×58 m envelope). Church mass modelled as 26×24 m portion inside the footprint; footprint_problem flagged merged. Candidate 1 (383 m², 22.8 m south) is consistent with parsonage/south wing, rejected for church.
Chosen GERS `1c0e97dd-7a78-4278-adb1-df34bd199129` v4, score 37.2, dist 2.8 m,
area 1537 m², sources Microsoft ML Buildings, Overture height 4.6683831214904785.
Anchor = footprint ring vertex-mean (-108.06987445454546, 38.74074909090909), never the NRHP point [-108.06969133999996, 38.740462603000026].

## Model / stages / palette / heights

1. Massing: footprint-rooted 26.0×24.0 m block (u at -2.5°, front E), sanctuary block, steep pyramid/hip roof, three corner towers.
2. Openings/features: arched stained-glass windows, tower doors east, paired tower windows.
3. Refinement: sandstone foundation band, crenelated east bay, buttresses, tower caps.

Heights eave 7.5 m / total 13.5 m — Eave 7.5m/total 13.5m (tower) from photo proportion; Overture height 4.67m is merged-outline artefact, not used.
Gaps/inference: Exact church-only plan dimensions not stated; 26x24m taken from church portion of merged outline. Tower heights from photo proportion. Mapillary not used.

## Judge reviews

# Independent judge — delta/91000069

Judge did not sculpt this building. Compared candidate.gltf render (pipeline/render_gltf_png.py) against README Section 7 evidence and NPS photos cache where available.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Three towers squat, steep pyramid/gable roof and crenellated semicircular east bay not convincingly reproduced; church portion guessed inside merged outline.
footprintProblem: merged: church+parsonage+wings in one Overture outline; church modelled within
Pass bar: mean>=3.5, no category<3, footprint>=3.
