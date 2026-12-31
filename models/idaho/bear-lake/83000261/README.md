---
nrhp_ref: '83000261'
name: Russell Clayton Bungalow
state: idaho
county: bear-lake
city: Paris
address: 147 E. Center St.
gers_id: 16c9ffb9-3f49-44f7-ab37-09110762e3e8
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.3969735
lat: 42.227138499999995
eave_height_m: 3.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000261.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000261.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000261
sculpt: sculpt.py
anchor:
  lon: -111.3969735
  lat: 42.227138499999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000036c8242367d95bc01b800d88101d454036c8242367d95bc07ea99f37151d45404128efe368d95bc07ea99f37151d45404128efe368d95bc01b800d88101d454036c8242367d95bc01b800d88101d4540
  bbox:
  - -111.397027
  - 42.227067
  - -111.39692
  - 42.22721
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 3.0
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

# 83000261 — Russell Clayton Bungalow

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Small frame bungalow side-facing gables, hipped rear section; outset centered gabled porch on lean trebled posts on squared rough-stuccoed concrete pillars continuous with foundation, figure-four brackets/exposed rafters; clapboard body/gable; front door centered under porch, paired four-light-upper windows either side, tripled set west end-wall, shed box bay east, east entry hipped rear; two interior brick chimneys centered/left behind ridge, plain concrete caps. Photo from southwest.

## Match decision

Nearest 16c9ffb9 v1 dist2.8m area139m2 bbox8.8x15.8; main plus rear hip inset, far north remainder plinth. Eastern 237m2 candidate rejected as neighbour/merged. Note same NRHP point is erroneously also assigned to Sheidigger (82000303, S of Paris); address/UTM here (147 E Center, 467310/4674865) fit this footprint.
Candidate 16c9ffb9-3f49-44f7-ab37-09110762e3e8 v1 score 37.2 dist 2.8m area 139.4m2.
Anchor = footprint ring vertex-mean (-111.3969735, 42.227138499999995), never the NRHP point
(-111.39688611799994, 42.22713142300006).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north, rotated 0 deg);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where shingle gables meet siding.

Heights eave 3.6 m / total 6.4 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.88, 0.85, 0.78, 1], roof [0.32, 0.28, 0.25, 1],
accent [0.1, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Trebled posts simplified to grouped columns; box bay as panel/bay on east wall within footprint.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 3/2/2/3/2 = 2.4
Verdict: HELD
Largest discrepancy: Outset centred gabled porch and front door missing from south front; 139 m2 outline overstates house with north cream plinth
footprintProblem: too-big

Side-gabled bungalow with paired front windows, triple west windows, east box-bay window/door and two chimneys is partly present. Documented centred porch on trebled posts/pillars with door beneath is absent, leaving blank wall between window pairs; gable texture is shingle-patterned despite clapboard specification. Footprint cap also applies.

Fix round (stage-5, candidate byte-identical, no stage-4): house inset north so outset centred gabled porch sits within outline (deck, gabled roof, beams, trebled posts on stuccoed pillars, front door centred under porch, paired windows either side); quiet earth plinth (cap remains); north/rear openings, plain sash. Scores/verdict unchanged pending re-judge.

Final scores: 3/4/4/3/2 = 3.2
Verdict: HELD
Largest discrepancy: 139 m2 outline overstates house with north plinth; gable shingle-pattern texture vs clapboard
footprintProblem: too-big
Fixes verified: outset centred gabled porch within outline with deck, beams, trebled posts on stuccoed pillars, centred front door and paired windows either side; quiet earth plinth, north/rear openings, plain sash. Triple west windows, east box bay/door and two chimneys present. Footprint cap applies.
