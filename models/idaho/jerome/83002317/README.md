---
nrhp_ref: '83002317'
name: Barnes, Tom, Barn
state: idaho
county: jerome
city: Jerome
address: E of Jerome
gers_id: 57ccc7c8-acc8-4c22-9869-29f85995b08a
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.2970235
lat: 42.664473
eave_height_m: 3.1
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002317.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002317.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002317
sculpt: sculpt.py
anchor:
  lon: -114.2970235
  lat: 42.664473
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b7b75b9203935cc0931804560e554540b7b75b9203935cc0a0fa07910c554540a69a594b01935cc0a0fa07910c554540a69a594b01935cc0931804560e554540b7b75b9203935cc0931804560e554540
  bbox:
  - -114.297093
  - 42.664446
  - -114.296954
  - 42.6645
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002317 — Barnes, Tom, Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

Section 7 + photo viewed from southeast. 1930 barn approx 30x54ft, high rainbow roof with kick at close eaves, almost no gable overhang, main entrance large double frame sliding door full height of stone wall midway on longer dimension, shiplap gable walls above one-story rubble walls, pointed hay hood/hay door right gable, left gable centred hay-mow door and two small rectangular windows midway toward widest gable, narrow full-height door offset right of centre left end, 28-inch walls, mud/plaster/pointed mortar, masonry in disrepair.

## Match decision

Nearest outline 11.4x6.0m at 10.3m too small/fragment vs documented 9.1x16.5m; modelled at documented size centred on outline, footprint_problem too-small. Rejected eastern L-shaped candidate 19.7m away by proximity. Chosen 57ccc7c8-acc8-4c22-9869-29f85995b08a v4 score 29.7,
dist 10.3 m, area 67.9 m2. Anchor = footprint ring
vertex-mean (-114.2970235, 42.664473), never the NRHP point (-114.29694343299997, 42.66459258500004).
footprintProblem: too-small

## Model / stages / palette / heights

1. Massing: documented-size historic block inset in/rooted on footprint
   (frame u=east, v=north); merged/oversize remainder demoted to low plinth.
2. Openings/features: documented bay rhythm, doors and windows, proud of
   exterior walls (plain flat sash, dark glazing [0.10, 0.14, 0.18]).
3. Refinement: bands, chimneys, porch/steps, dormers/cupolas as documented;
   lettering not modelled.

Heights eave 3.1 m / total 8.6 m from nomination form,
documented dimensions and photo proportion. Wall [0.26, 0.21, 0.18, 1], roof
[0.5, 0.45, 0.38, 1], accent [0.1, 0.14, 0.18, 1], texture stone; wall texture carries
colour, wall baseColorFactor white.
Gaps: Model extends beyond outline to documented size; disrepair not modelled.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — stage-3 — 83002317 Barnes, Tom, Barn

Method: independent judge (not sculptor); rendered `rounds/stage-3.gltf` in 4 azimuths (45/135/225/315), z-buffered and texture-aware (wall texture carries colour), and compared against nomination Section 7 text and Photos sheets in cache-tranche2-21 plus the README match/evidence record. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; footprint fit capped below 3 where footprintProblem is too-big/too-small/unsure/wrong-shape/wrong-building (one-of-several treated as unsure).

## Scores
- massing/roof: 4
- openings/bays: 4
- features: 3
- materials/color: 3
- footprint fit: 2
- mean: 3.20

## Verdict
HELD

## Largest discrepancy
Nearest outline 11.4x6.0m is a fragment versus documented 9.1x16.5m barn; model built to documented size centred on it (render extent ~17.8m with hood), footprint fit capped.

## footprintProblem
too-small

High rainbow roof with eave kick, shiplap gables over rubble walls, pointed hay hood/door, left-gable hay-mow door with two small windows and full-height sliding door match southeast photo.

## Fix note
Fix round (stage-5): hay hood enlarged, sliding-door frame and eave band strengthened. Cap is identity/footprint-based (too-small fragment outline vs documented 30x54 ft barn built to documented size) — not cosmetically fixable.

Final scores: 4/4/4/3/2 = 3.40
Verdict: HELD
Largest discrepancy: Outline is a fragment versus the documented 9.1x16.5 m barn built to documented size centred on it.
footprintProblem: too-small
Enlarged hay hood, sliding-door frame and eave band strengthen the high rainbow roof, shiplap gables over rubble walls, pointed hay hood/door, hay-mow door with small windows and full-height sliding door matching the photo. Geometry passes; footprint fit is capped.
