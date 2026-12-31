---
nrhp_ref: '93000521'
name: Moqui Ranger Station
state: arizona
county: coconino
city: Tusayan
address: Off US 180 N of Tusayan, Kaibab NF
gers_id: 87cb1a0c-0c99-463b-a074-4babc5ca2abc
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.1211607
lat: 35.98784242
eave_height_m: 3.4
total_height_m: 6.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000521.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000521.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000521
sculpt: sculpt.py
anchor:
  lon: -112.1211607
  lat: 35.98784242
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000554b3acac1075cc0ee04fbaf73fe41403d7c9928c2075cc0321a9e0370fe414068bc6367c0075cc0cd542d8e6ffe4140808b0409c0075cc0f57fb33973fe4140554b3acac1075cc0ee04fbaf73fe4140
  bbox:
  - -112.1212255
  - 35.9877794
  - -112.1210959
  - 35.9879055
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000521 — Moqui Ranger Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate).
Status held: stage-5 fix candidate awaiting independent re-judge (see JUDGE.md for stage-3 scores/verdict).

## Evidence (text+photos)

Section 7 + photo viewed: Moqui Ranger Station 1939-42, 6 stone buildings: battered random-ashlar sandstone/sandy-limestone veneer (rose-coloured), moderately pitched gable roofs cedar shakes, exposed log purlins/rafters wide eaves, gable ends horizontal beveled siding, 4/1-6/1 wood sash, dwelling massive external stone chimney near entry. Photo: long stone dwelling, two stone chimneys, grouped windows, entry steps at chimney end.

## Match decision

Chosen GERS `87cb1a0c-0c99-463b-a074-4babc5ca2abc` v4, score 27.9, dist 12.1 m,
area 122.6 m², sources Microsoft ML Buildings, candidate name None.
Nearest 122.6 m2 at 12.1 m score 27.9; 'Tusayan Ranger Station' 316.8 m2 at 135 m is later office across road per Section 7, rejected. Modelled as dwelling-type stone building; which of 6 contributors uncertain.
Identity: identity_held: assumptive nearest, which contributor uncertain.
Anchor = footprint ring vertex-mean (-112.12116070, 35.98784242), never the NRHP point
(-112.12113849099995, 35.98800752600005).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at -99.29°,
   u -6.3..6.3 m, v -4.9..4.9 m), roof form per evidence;
   cross-gables kept as intersecting legs where documented.
2. Openings/features: bay rhythm, doors/windows on modelled walls (never bbox),
   porches attached to modelled walls and legible.
3. Refinement: bands/cornices, chimneys/dormers only where evidenced, signage
   bands (lettering not modelled), steps/rails/piers as documented.
5. Fix round (judge largest discrepancy): dwelling-type form improved honestly: beveled-siding (trim) gable ends, entry moved to long side near chimney end, grouped sash, stepped battered stone base, brackets both eaves; identity cap unchanged.
   Regression vs stage-3 render-checked; no irregular/overlapping openings added.

Palette wall [0.62, 0.48, 0.38, 1] / roof [0.42, 0.34, 0.26, 1] / accent [0.28, 0.22, 0.17, 1], texture stone —
from evidence materials, not generic tan. Heights eave 3.4 m / total
6.1 m. Eave 3.4/total 6.1 m from photo; Overture 3.57 m near eave.
Gaps/inference flagged in held_reason and match decision; unseen elevations
follow documented rhythm. Mapillary not used — NPS evidence as labelled above.

## Judge reviews

# Judge review - 93000521 Moqui Ranger Station

Separate critical judge (not the sculptor), tranche az6-2. Compared candidate.gltf render and sculpt geometry against nomination Section 7 / inventory form and photos in cache-az6-2; renderer is tan/texture-blind, so materials scored from README palette/texture. Identity caps applied honestly per README identity_held flags.

Scores: 4/3.5/4/4/2.5 = 3.60
Verdict: HELD
Largest discrepancy: assumptive nearest footprint (12.1 m, score 27.9) among six stone contributors; which building this is remains uncertain
footprintProblem: complex

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

Section 7 + photo: six battered random-ashlar sandstone/sandy-limestone buildings, rose-coloured veneer, moderately pitched cedar-shake gables, exposed log purlins/rafters, wide eaves, beveled-siding gable ends, 4/1-6/1 sash, dwelling with massive external stone chimney. As a dwelling-type model it is strong: long stone mass, wide eaves, brackets, battered base, two stone chimneys as photographed, grouped windows. Entry in the chimney gable end and regularised window spacing are inferred; gable-end siding change is not read.

Regression/detail: window rhythm regular, both chimneys present, no invented dormers/signage. Held on identity, not form.

## Re-judge after stage-5 fix - 93000521

Separate critical re-judge (not the sculptor/fixer), tranche az6-2. Rendered candidate.gltf (byte-identical to rounds/stage-5.gltf) and rounds/stage-3.gltf, compared against nomination Section 7 / inventory form and photos in cache-az6-2; renderer is tan/texture-blind, so materials scored from README palette/texture. Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Identity caps applied honestly per README identity_held flags.

Final scores: 4/4/4/4/2.5 = 3.70
Verdict: HELD
Largest discrepancy: assumptive nearest footprint (12.1 m, score 27.9) among six stone contributors; which building this is remains uncertain
footprintProblem: complex

Stage-5 improves the dwelling-type form honestly: beveled-siding gable ends, entry moved to the long side near the chimney end with steps, grouped 4/1-6/1 sash, stepped battered stone base, brackets on both eaves, wide eaves with exposed log purlins/rafters, rose-coloured random-ashlar sandstone palette and both stone chimneys as photographed. Long stone mass and moderately pitched cedar-shake gable match Section 7 and the primary-elevation photo.

Regression/detail: window rhythm regular and grouped vs stage-3, no irregular complexity; both chimneys present, no invented dormers/signage. Held on identity alone: footprint fit capped below 3.
