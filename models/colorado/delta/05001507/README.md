---
gers_id: 370f843f-6b2c-43f8-8623-31dbff7ef438
overture_version: '4'
footprint_problem: reassigned
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
eave_height_m: '7.2'
total_height_m: '11.0'
lon: '-107.97123523333333'
lat: '38.82890546666667'
anchor:
  lon: -107.97123523333333
  lat: 38.82890546666667
publishable: false
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05001507 — First Presbyterian Church of Eckert

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF in cache)

Tall stone church 35×72 ft, raised basement and tall main floor, basaltic rubble stone grey-black random coursing, concrete foundation/water table. South facade symmetrical, wide central stairway, raised main entry pair of wood doors, tall stone bell tower, narrow wood gable over entry. Large side-gabled roof exposed rafter ends/purlins, asphalt shingles, heavy brackets/stickwork, shaped shingles high on gables. Manse (1949) southern site and stone addition southwest are separate.

## Match decision

REASSIGNED by site layout: nomination places church in northern area, manse south, addition southwest. Top candidate (34.3, middle) and second (south) rejected as addition/manse; northern candidate (score 2.4, 37.6 m) chosen and nomination dimensions 21.9×10.7 m modelled. Flagged strongly for judge.
Chosen GERS `370f843f-6b2c-43f8-8623-31dbff7ef438` v4, score 2.4, dist 37.6 m,
area 128 m², sources Microsoft ML Buildings, Overture height None.
Anchor = footprint ring vertex-mean (-107.97123523333333, 38.82890546666667), never the NRHP point [-107.97123611599994, 38.82849720200005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 21.9×10.7 m block (u at -89.3°, front E), tall stone nave side-gable + south bell tower.
2. Openings/features: arched basement/main windows, raised double door.
3. Refinement: water-table band, entry stair, brackets.

Heights eave 7.2 m / total 11.0 m — Eave 7.2m/total 11.0m ridge, tower taller in features; raised basement+tall floor per text.
Gaps/inference: Footprint smaller than text plan; text dims modelled, anchor from chosen footprint. Mapillary not used.

## Judge reviews

# Independent judge — delta/05001507

Judge did not sculpt this building. Compared candidate.gltf render (pipeline/render_gltf_png.py) against README Section 7 evidence and NPS photos cache where available.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 4/3/3/4/2 = 3.20
Verdict: HELD
Largest discrepancy: Chosen northern footprint (128 m2) far smaller than 35x72 ft text plan modelled at 21.9x10.7 m; tower/entry present but brackets/stickwork coarse.
footprintProblem: reassigned: northern footprint chosen over higher scores; score 2.4, area/text mismatch
Pass bar: mean>=3.5, no category<3, footprint>=3.
