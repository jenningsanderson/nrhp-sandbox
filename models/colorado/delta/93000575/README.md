---
gers_id: be10ffe1-569b-4d42-b1fc-402f88f3dc97
overture_version: '2'
footprint_problem: split
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
eave_height_m: '9.0'
total_height_m: '10.2'
lon: '-108.070433'
lat: '38.74074865'
anchor:
  lon: -108.070433
  lat: 38.74074865
publishable: false
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000575 — Egyptian Theater

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed (west facade + auditorium))

Egyptian Revival theatre, brick walls, concrete foundation. Battered-wall upper main facade, second-story straight-headed windows with inclined jambs, large vulture-and-sun-disk relief in frieze above entrance, smooth stucco second story, blue ceramic tile first story, glass entrance doors with ticket booth, flat marquee with inclined sides and Egyptian-motif neon sign, hieroglyph panels over second-story windows, poster cases flanking entrance.

## Match decision

REJECTED point-in candidate (score 90, 36.6×8.1 m strip) and third candidate (36.5×7.5 m strip): Main Street row split into strips. Chosen named "Egyptian Theatre" candidate score 60.5 at 3.0 m, 36.7×14.1 m — facade width/depth fit photo and theatre plan.
Chosen GERS `be10ffe1-569b-4d42-b1fc-402f88f3dc97` v2, score 60.5, dist 3.0 m,
area 520 m², sources OpenStreetMap, Microsoft ML Buildings, Overture height 6.262881278991699.
Anchor = footprint ring vertex-mean (-108.070433, 38.74074865), never the NRHP point [-108.07036611299998, 38.740839906000076].

## Model / stages / palette / heights

1. Massing: footprint-rooted 36.7×14.1 m block (u at 0.9°, front W), tall flat-roof auditorium block, battered facade bays.
2. Openings/features: glass entrance/ticket booth, two upper windows with panels, poster cases.
3. Refinement: marquee, sign panel, frieze relief box, tile band.

Heights eave 9.0 m / total 10.2 m — Eave 9.0m/total 10.2m parapet from facade photo proportion (2-story front, tall auditorium); no Overture height on chosen candidate.
Gaps/inference: Side walls party walls, no openings modelled; sign lettering not modelled. Mapillary not used.

## Judge reviews

# Independent judge — delta/93000575

Judge did not sculpt this building. Compared candidate.gltf render (pipeline/render_gltf_png.py) against README Section 7 evidence and NPS photos cache where available.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/4/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Battered facade, vulture/sun-disk relief and hieroglyph panels generic; marquee/sign present but lettering absent.
footprintProblem: split row: named middle footprint chosen over point-in strip
Pass bar: mean>=3.5, no category<3, footprint>=3.
