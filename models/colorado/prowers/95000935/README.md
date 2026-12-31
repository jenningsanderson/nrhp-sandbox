---
gers_id: 7327aaf8-07bd-4323-86e9-bf33c64e32ff
overture_version: '1'
footprint_problem: oversize
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
eave_height_m: '4.6'
total_height_m: '7.6'
lon: '-102.1233427'
lat: '38.05039382142858'
anchor:
  lon: -102.1233427
  lat: 38.05039382142858
publishable: false
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95000935 — Holly Santa Fe Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos viewed (east gable + long elevation))

Rectangular 28×161 ft one-story red-brick depot parallel to track, concrete foundation/coping/lugsills/lintels/keystones/stringcourse. East passenger/baggage section gabled roof with eight-foot overhanging eaves and exposed rafters, cross-gabled projections north and south with modified curvilinear gables and concrete Santa Fe emblems, basket-handle arched openings with elliptical transoms. West freight section stepped parapet, small high windows, large freight doors.

## Match decision

Score 35.8 at 4.2 m, margin 20.1. Footprint envelope 56.3×15.6 m includes platform/overhangs; nomination dimensions 49.1×8.5 m modelled inside it, flagged.
Chosen GERS `7327aaf8-07bd-4323-86e9-bf33c64e32ff` v1, score 35.8, dist 4.2 m,
area 693 m², sources OpenStreetMap, Overture height None.
Anchor = footprint ring vertex-mean (-102.1233427, 38.05039382142858), never the NRHP point [-102.12382689099996, 38.05042338800007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 49.1×8.5 m block (u at -4.2°, front N), long one-story gabled depot, cross-gables east.
2. Openings/features: arched passenger openings, small freight windows/doors.
3. Refinement: stringcourse, emblem panels, eave overhang.

Heights eave 4.6 m / total 7.6 m — Eave 4.6m/total 7.6m ridge from photo + 28ft width gable; no Overture height.
Gaps/inference: Freight parapet section roof simplified to main gable; lettering omitted. Mapillary not used.

## Judge reviews

# Independent judge — prowers/95000935

Judge did not sculpt this building. Compared candidate.gltf render (pipeline/render_gltf_png.py) against README Section 7 evidence and NPS photos cache where available.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: West freight stepped-parapet section roofed as main gable; curvilinear cross-gables/Santa Fe emblems and arched openings coarse, brick pale.
footprintProblem: oversize: platform/overhangs in outline; text dims modelled
Pass bar: mean>=3.5, no category<3, footprint>=3.
