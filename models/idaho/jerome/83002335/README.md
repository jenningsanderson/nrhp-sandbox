---
nrhp_ref: '83002335'
name: Lee, J. O., House
state: idaho
county: jerome
city: Jerome
address: 5th Ave., E.
gers_id: a4edc00f-9aef-465e-b3b0-dc62d0c446b2
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.51362792500001
lat: 42.7291652375
eave_height_m: 3.5
total_height_m: 6.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002335.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002335.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002335
sculpt: sculpt.py
anchor:
  lon: -114.51362792500001
  lat: 42.7291652375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000ca8cb795dea05cc0abc6b71c545d4540a0e293a9dda05cc0bd039722545d4540839bd6b7dda05cc061eea4cf585d45406490604fe0a05cc0c1f6ddbe585d454075b63643e0a05cc04c76c7bd545d454052afa591e0a05cc022f719bc545d45403451df8de0a05cc07657d17a535d4540a00d0a94dea05cc0c3503d88535d4540ca8cb795dea05cc0abc6b71c545d4540
  bbox:
  - -114.5137066
  - 42.7291101
  - -114.5135292
  - 42.7292728
publishable: false
footprint_problem: too-big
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

# 83002335 — Lee, J. O., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1.5-story bungalow approx 40 ft square, shingled lateral shallow gable roof wide eaves exposed rafters, large gable dormer offset right on front roof balanced by outset sunroom approx 20x8 ft extending beyond left wall with low intersecting gable roof, gable dormer centered back roof, each dormer panel of four windows, dark brown shingled gables, panel of three windows centered in both gable walls, first-story bay left wall with pent gable roof, tapered square column on battered stone pier at sunroom entrance, nine-pane casements partially enclosing sunroom, white wood trim. Photo: view from south, sunroom left, dormer right.

## Match decision

Nearest footprint 5.8 m from point, 14.5x18.1 m / 227 m2 merged outline vs documented 12.2 m square + sunroom; documented massing inset offset toward NRHP point, outline not filled. Distinct GERS from Honey House next door. Chosen a4edc00f-9aef-465e-b3b0-dc62d0c446b2 v4 score 34.2, dist 5.8 m,
area 226.9 m2, Overture release 2026-12-16.0. Anchor = footprint ring
vertex-mean (-114.5136279, 42.7291652), never the NRHP point
(-114.51375572099994, 42.72907294300006).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: documented-size blocks/roofs inset in the footprint where the
   outline is merged/oversize (frame u=east, v=north); no plinth filling.
2. Openings/features: documented bay rhythm, plain dark sash proud of walls
   on explicit outward normals, concrete lintel strips; no invented grids.
3. Refinement: bands, chimneys, porch/dormer/steps as documented;
   lettering not modelled.

Heights eave 3.5 m / total 6.7 m from documented dimensions
and photo proportion. Wall [0.33, 0.28, 0.23, 1], roof [0.34, 0.31, 0.28, 1],
accent [0.10, 0.14, 0.18, 1], texture stone (baseColorFactor white/default,
texture carries wall color).
Gaps: Bay on west wall simplified; sunroom glazing plain panels.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 83002335

Independent stage-3 judge (did not sculpt this model). Rendered
`rounds/stage-3.gltf` at four azimuths (45/135/225/315 degrees) with a
z-buffered renderer and compared against nomination Section 7 text and
Photos sheet in cache-tranche2-22, plus the match record in README.md.
Wall texture is not shown by the renderer; materials scored from glTF
material/texture assignments. Pass bar: mean>=3.5, no category<3,
footprint fit>=3; too-big/too-small/unsure-match/wrong-shape/wrong-building
cap footprint fit below 3.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Merged outline is 14.5x18.1 m/227 m2 versus the documented 40 ft-square house plus sunroom, and model depth stretches to about 16.2 m, so extent/placement is unverified and footprint fit is capped.
footprintProblem: too-big

Offset front gable dormer with four windows, outset glazed sunroom, rear dormer and side bay are present as in the south photo, but dormer windows are undersized, centred three-window gable panels are absent, and dark-brown shingled gables are not distinct.

Fix round (stage-5): depth compressed (sunroom shortened, northern merged-outline remainder demoted to 0.4 m plinth), dormer windows enlarged, centred three-window gable panels added to west gable (east enlarged), dark-brown shingled gables strengthened.

Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Front/rear dormer windows remain dark panes sunk in the dark roof slope rather than on raised dormer faces as in the south photo, and building depth is still stretched.
footprintProblem: merged

Re-judged candidate.gltf against Section 7 and the south photo: dormer windows are enlarged to four per dormer, centred three-window gable panels are present east/west, dark-brown shingled gables are strengthened, and the northern plinth is modest in plan (slab-only about 17% of building plan), lifting the footprint cap to merged. Sunroom glazing is plain trim-tinted framing and dormer form keeps massing/openings at 3.
