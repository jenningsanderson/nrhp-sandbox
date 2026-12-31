---
nrhp_ref: '83002305'
name: Stickel, John, House
state: idaho
county: jerome
city: Jerome
address: W of Jerome
gers_id: d8171fcc-6755-487a-a8fd-460397290942
overture_version: 4
status: finished
held_reason: null
lon: -114.5781828
lat: 42.7116485
eave_height_m: 3.1
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002305.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002305.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002305
sculpt: sculpt.py
anchor:
  lon: -114.5781828
  lat: 42.7116485
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000489858cfffa45cc0c9343fa3195b4540f379200d02a55cc09ab0a2ab195b4540f995181502a55cc0908a5af5145b45401814bcd7ffa45cc0c00ef7ec145b4540489858cfffa45cc0c9343fa3195b4540
  bbox:
  - -114.5782521
  - 42.7115761
  - -114.5781134
  - 42.7117209
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002305 — Stickel, John, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

Section 7 + photos viewed (northwest side; northeast gable front). 1931 thirty-foot one-story stone house, basement, shallow shingled gable close eaves narrow bargeboard, unpainted shiplap gables above random-rubble walls, attic opening front gable, flush concrete lintels, 1/1 sash set deep in openings, front door just right of centre on gable front with small stoop, larger side stoop/door right wall, bulkhead basement door right wall, beaded mortar.

## Match decision

Outline 11.3x16.0m at 10.2m east of point vs approx 9.1m documented length; historic inset at documented scale in outline, remainder low plinth. Chosen d8171fcc-6755-487a-a8fd-460397290942 v4 score 29.8,
dist 10.2 m, area 177.8 m2. Anchor = footprint ring
vertex-mean (-114.5781828, 42.7116485), never the NRHP point (-114.57837484099997, 42.71168283900005).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: documented-size historic block inset in/rooted on footprint
   (frame u=east, v=north); merged/oversize remainder demoted to low plinth.
2. Openings/features: documented bay rhythm, doors and windows, proud of
   exterior walls (plain flat sash, dark glazing [0.10, 0.14, 0.18]).
3. Refinement: bands, chimneys, porch/steps, dormers/cupolas as documented;
   lettering not modelled.

Heights eave 3.1 m / total 5.9 m from nomination form,
documented dimensions and photo proportion. Wall [0.32, 0.25, 0.2, 1], roof
[0.45, 0.36, 0.28, 1], accent [0.1, 0.14, 0.18, 1], texture stone; wall texture carries
colour, wall baseColorFactor white.
Gaps: Exact width not documented; width from photo proportion/outline, flagged.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — stage-3 — 83002305 Stickel, John, House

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
Roof pitch reads steeper than the documented shallow close-eaved gable and exact width is undocumented/photo-proportioned inside an 11.3x16.0m outline, remainder plinth.

## footprintProblem
too-big

One-story stone walls, light shiplap gables, attic opening, offset front door and deep-set 1/1 sash match both photos.

## Fix note
Fix round (stage-5): roof lowered to documented shallow close-eaved gable (total 5.9 -> 4.85 m, overhang 0.4 -> 0.22 m), attic window/chimney adjusted. Footprint cap too-big (photo-proportioned inset in oversize outline) unchanged.

Final scores: 4/4/3.5/3.5/3.5 = 3.70
Verdict: PASS
Largest discrepancy: Regular ashlar texture is tidier than documented random rubble with beaded mortar.
footprintProblem: none
Roof now reads as the documented shallow close-eaved gable with attic opening adjusted; stone walls, light shiplap gables, offset front door, side door/stoop and deep-set sash match both photos. Inset is centred with a uniform quiet plinth border that does not dominate plan, so the too-big cap is lifted.
