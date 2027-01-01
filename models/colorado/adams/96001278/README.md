---
gers_id: e9ef27c5-5725-4208-8136-6c231d40d1c0
overture_version: '1'
footprint_problem: assumptive
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
eave_height_m: '5.8'
total_height_m: '9.4'
lon: '-104.869607'
lat: '39.743600975'
anchor:
  lon: -104.869607
  lat: 39.743600975
publishable: false
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96001278 — Wilson, Blanche A., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos viewed (front/east + rear))

Two-story Late Victorian Queen Anne, cream-painted low-fire red brick, coral trim, square plan asymmetrical composition, steep irregular wood-shingle roof with intersecting gables, fishscale/angle-cut shingle gable ends. Segmental arches first floor, paired arched east-facade windows, belt courses and dentils, front porch reconstructed 1990-91, two brick chimneys, front gabled dormer with diamond window, hipped rear extension.

## Match decision

ASSUMPTIVE named match: nomination states "Wilson House (now known as Centennial House)"; chosen candidate named Centennial House score 23.7 at 16.3 m. Nearest unnamed candidate (26.7, 13.3 m, north) rejected as neighbouring house. Flagged for judge identity check.
Chosen GERS `e9ef27c5-5725-4208-8136-6c231d40d1c0` v1, score 23.7, dist 16.3 m,
area 72 m², sources OpenStreetMap, USGS Lidar, Overture height 8.5.
Anchor = footprint ring vertex-mean (-104.869607, 39.743600975), never the NRHP point [-104.86957978599997, 39.74377980600008].

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.1×7.8 m block (u at -0.6°, front E), square 2-story block, steep intersecting gables.
2. Openings/features: paired arched east windows, sash rows.
3. Refinement: front porch, chimneys, belt courses, dormer.

Heights eave 5.8 m / total 9.4 m — Eave 5.8m/total 9.4m photo proportion; Overture height 8.5m on chosen candidate corroborates ridge.
Gaps/inference: Intersecting gable geometry simplified to main + cross gable. Mapillary not used.

## Judge reviews

# Independent judge — adams/96001278

Judge did not sculpt this building. Compared candidate.gltf render (pipeline/render_gltf_png.py) against README Section 7 evidence and NPS photos cache where available.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 4/3/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Intersecting gables/fishscale ends and diamond dormer simplified; identity rests on named Centennial House candidate.
footprintProblem: assumptive: named candidate chosen over nearer unnamed
Pass bar: mean>=3.5, no category<3, footprint>=3.
