---
nrhp_ref: '83002307'
name: Thomason Rice Barn
state: idaho
county: jerome
city: Jerome
address: E of Jerome
gers_id: e92c5bbd-c151-4d49-a869-62015ec4266b
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.3842348
lat: 42.6944443
eave_height_m: 3.2
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002307.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002307.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002307
sculpt: sculpt.py
anchor:
  lon: -114.3842348
  lat: 42.6944443
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000dd7d8e8f96985cc08bfd65f7e4584540d0566f1e98985cc0d8c8bfe0e45845407120240b98985cc039679f22e258454048a7ae7c96985cc0805b1c3ae2584540dd7d8e8f96985cc08bfd65f7e4584540
  bbox:
  - -114.3842846
  - 42.6944011
  - -114.384185
  - 42.6944875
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

# 83002307 — Thomason Rice Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

Section 7 + photo viewed from southeast. 1930 barn approx 40ft square, shingled roof with break/flared close eaves (rainbow/gambrel profile in photo), exposed rafters, clapboard gables above one-story stone walls, centred hay door with vertical siding below pointed hay hood, hay-mow door lower centre gable front, two small square windows lower frame front, centred full-height sliding door front and rear, single door offset left of facade with small square window, no windows right wall, three square six-pane casements left wall, deep-set windows, white-beaded mortar.

## Match decision

Nearest outline 8.1x9.6m at 6.1m is too small vs documented 12.2x12.2m (ML partial roof); modelled at documented size centred on outline, footprint_problem too-small. Rejected 31.8m candidate as farther/smaller-area neighbour. Chosen e92c5bbd-c151-4d49-a869-62015ec4266b v4 score 33.9,
dist 6.1 m, area 72.0 m2. Anchor = footprint ring
vertex-mean (-114.3842348, 42.6944443), never the NRHP point (-114.38415572699995, 42.69435305400003).
footprintProblem: too-small

## Model / stages / palette / heights

1. Massing: documented-size historic block inset in/rooted on footprint
   (frame u=east, v=north); merged/oversize remainder demoted to low plinth.
2. Openings/features: documented bay rhythm, doors and windows, proud of
   exterior walls (plain flat sash, dark glazing [0.10, 0.14, 0.18]).
3. Refinement: bands, chimneys, porch/steps, dormers/cupolas as documented;
   lettering not modelled.

Heights eave 3.2 m / total 8.2 m from nomination form,
documented dimensions and photo proportion. Wall [0.26, 0.21, 0.18, 1], roof
[0.48, 0.42, 0.36, 1], accent [0.1, 0.14, 0.18, 1], texture stone; wall texture carries
colour, wall baseColorFactor white.
Gaps: Model extends beyond outline to documented size; hay hood simplified.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — stage-3 — 83002307 Thomason Rice Barn

Method: independent judge (not sculptor); rendered `rounds/stage-3.gltf` in 4 azimuths (45/135/225/315), z-buffered and texture-aware (wall texture carries colour), and compared against nomination Section 7 text and Photos sheets in cache-tranche2-21 plus the README match/evidence record. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; footprint fit capped below 3 where footprintProblem is too-big/too-small/unsure/wrong-shape/wrong-building (one-of-several treated as unsure).

## Scores
- massing/roof: 4
- openings/bays: 4
- features: 4
- materials/color: 3
- footprint fit: 2
- mean: 3.40

## Verdict
HELD

## Largest discrepancy
Chosen outline 8.1x9.6m is a partial-roof fragment versus documented ~12.2x12.2m barn; model is built to documented size centred on it, so footprint fit is capped despite good geometry.

## footprintProblem
too-small

Rainbow/flared roof, centred hay door under pointed hood, full-height sliding doors, small square front windows, three left-wall casements and clapboard gable over stone walls match southeast photo.

## Fix note
Fix round (stage-5): hay hood enlarged, sliding/hay door trim frames and eave band strengthened. Cap is identity/footprint-based (too-small: outline is a partial-roof fragment vs documented 40 ft square barn built to documented size) — not cosmetically fixable.

Final scores: 4/4/4/3/2 = 3.40
Verdict: HELD
Largest discrepancy: Outline is a partial-roof fragment versus the documented ~12.2x12.2 m barn built to documented size centred on it.
footprintProblem: too-small
Enlarged hay hood, sliding/hay door trim and eave band strengthen an already faithful rainbow roof, centred hay door, full-height sliding doors, small square windows, three side casements and clapboard-over-stone walls. Geometry passes; footprint fit is capped by the too-small outline.
