---
nrhp_ref: '82000312'
name: Arthur Taylor House
state: idaho
county: bear-lake
city: Paris
address: W. 2nd North
gers_id: 1e0617fb-202f-4310-b180-0a4d40275d6d
overture_version: 2
status: finished
held_reason: null
lon: -111.406919
lat: 42.2314675
eave_height_m: 3.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000312.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000312.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000312
sculpt: sculpt.py
anchor:
  lon: -111.406919
  lat: 42.2314675
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000fb93f8dc09da5bc01840f850a21d454083fb010f0cda5bc01840f850a21d454083fb010f0cda5bc0265646239f1d4540fb93f8dc09da5bc0265646239f1d4540fb93f8dc09da5bc01840f850a21d4540
  bbox:
  - -111.406986
  - 42.231419
  - -111.406852
  - 42.231516
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000312 — Arthur Taylor House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Frame shiplap ell-shaped: laterally-placed one-and-a-half story mansard main block, one-story gabled section left front, low hip one-story ell right rear with transomed door/corbelled chimney; hip running porch across facade east from front intersection continuing along east side to rear ell; scroll apron front gable, circular attic light beneath, gabled wall dormers above front/side porch roofs with triangular gable lights, fan brackets/spindle balustrade east; transomed doors, two-over-two sash with caps. Photos from southeast/south.

## Match decision

Nearest 1e0617fb v2 dist4.3m area118m2 11x10.7 fits main+front/rear ells+porch; small 40.9m2 candidate 5m east is too small for whole house, rejected. Point NE offset within UTM rounding.
Candidate 1e0617fb-202f-4310-b180-0a4d40275d6d v2 score 35.7 dist 4.3m area 118.4m2.
Anchor = footprint ring vertex-mean (-111.406919, 42.2314675), never the NRHP point
(-111.40685124899994, 42.23155451100007).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north, rotated 0 deg);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where shingle gables meet siding.

Heights eave 3.6 m / total 7.4 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.88, 0.85, 0.78, 1], roof [0.32, 0.28, 0.25, 1],
accent [0.1, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Scroll apron/spindlework simplified; modern front-ell window shown plain.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 3/3/3/4/4 = 3.4
Verdict: HELD
Largest discrepancy: Running front porch roof is not legible on south facade; mansard/ell crossing reads as generic hip massing
footprintProblem: none

Front gable with circular attic light, gabled dormers in mansard shoulder, east porch columns, rear ell and cream shiplap are present and footprint 118 m2 is filled. South windows are overscaled, door/porch relationship is unclear, north elevation is blank, chimney reads tapered/overscaled from east, and scroll/spindle detail is absent. Below pass mean.

Fix round (stage-5, candidate byte-identical, no stage-4): running porch made legible: south+east fascia beams, stouter columns, entry step; front window reduced, north/west openings added, east chimney slimmed/lowered, plain sash. Scores/verdict unchanged pending re-judge.

Final scores: 3/3/4/4/4 = 3.6
Verdict: PASS
Largest discrepancy: Mansard/ell crossing still reads partly as generic hip massing from ends; scroll/spindle detail absent
footprintProblem: none
Fixes verified: running porch legible with south/east fascia beams, stouter columns, balustrade and entry step; front window reduced, north/west openings added, chimney slimmed/lowered, plain sash. Front gable circular attic light, gabled mansard dormers, rear ell and cream shiplap present; 118 m2 footprint filled.
