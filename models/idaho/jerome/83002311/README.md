---
nrhp_ref: '83002311'
name: Van Wagener, Jacob B., Caretaker's House
state: idaho
county: jerome
city: Jerome
address: SE of Jerome
gers_id: ec4fbfe4-2a8b-44f6-9cd6-d2e674863ca2
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.4441663
lat: 42.6837691
eave_height_m: 3.3
total_height_m: 6.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002311.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002311.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002311
sculpt: sculpt.py
anchor:
  lon: -114.4441663
  lat: 42.6837691
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000052b5824b6c9c5cc032546a9b87574540fd231d2f6e9c5cc0a39982908757454098e8e2256e9c5cc0bd2f78e283574540221add416c9c5cc0b72a89ec8357454052b5824b6c9c5cc032546a9b87574540
  bbox:
  - -114.4442251
  - 42.6837123
  - -114.4441075
  - 42.6838259
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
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

# 83002311 — Van Wagener, Jacob B., Caretaker's House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

Section 7 + photos viewed (southeast front addition; northwest stone wall). 1912 1.5-story caretaker house approx 28x30ft excluding lower frame additions on each gable end, shingled gable plain bargeboard, approx 8ft frame extension across original gable front with shallow hipped roof below centred horizontal gable window, entrance through side of addition, approx 12ft rear frame addition with back entrance, shingle siding additions, water table, basement horizontal casements with flat stone arches, dressed broken-coursed stone, orange-painted beading/trim (muted), concrete lintels/sills, 1/1 windows, centred brick chimney, exterior cinder-block chimney east wall.

## Match decision

Outline 9.6x12.6m at 12.2m; stone house plus reduced end additions fit outline, barn 200m south is separate ref 83002310. Chosen ec4fbfe4-2a8b-44f6-9cd6-d2e674863ca2 v4 score 27.8,
dist 12.2 m, area 117.3 m2. Anchor = footprint ring
vertex-mean (-114.4441663, 42.6837691), never the NRHP point (-114.44404671899997, 42.68361267800003).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: documented-size historic block inset in/rooted on footprint
   (frame u=east, v=north); merged/oversize remainder demoted to low plinth.
2. Openings/features: documented bay rhythm, doors and windows, proud of
   exterior walls (plain flat sash, dark glazing [0.10, 0.14, 0.18]).
3. Refinement: bands, chimneys, porch/steps, dormers/cupolas as documented;
   lettering not modelled.

Heights eave 3.3 m / total 6.7 m from nomination form,
documented dimensions and photo proportion. Wall [0.32, 0.25, 0.2, 1], roof
[0.45, 0.36, 0.28, 1], accent [0.1, 0.14, 0.18, 1], texture stone; wall texture carries
colour, wall baseColorFactor white.
Gaps: Additions reduced to fit outline; orange trim muted to trim material.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — stage-3 — 83002311 Van Wagener, Jacob B., Caretaker's House

Method: independent judge (not sculptor); rendered `rounds/stage-3.gltf` in 4 azimuths (45/135/225/315), z-buffered and texture-aware (wall texture carries colour), and compared against nomination Section 7 text and Photos sheets in cache-tranche2-21 plus the README match/evidence record. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; footprint fit capped below 3 where footprintProblem is too-big/too-small/unsure/wrong-shape/wrong-building (one-of-several treated as unsure).

## Scores
- massing/roof: 4
- openings/bays: 3
- features: 3
- materials/color: 3
- footprint fit: 3
- mean: 3.20

## Verdict
HELD

## Largest discrepancy
Frame end additions are reduced/cream rather than shingle-sided at documented ~8ft front and ~12ft rear extents, and orange beading/trim and basement casements with stone arches are lost.

## footprintProblem
none

1.5-story stone house, hipped front-addition roof below horizontal gable window, centred brick plus exterior cinder-block chimneys match photos; outline 9.6x12.6m at 12.2m keeps footprint fit at 3.

## Fix note
Fix round (stage-5): frame end additions rebuilt shingle-sided (roof material) at documented ~8 ft front / ~12 ft rear extents centred on outline, basement casements with stone-arch lintels and water-table band added.

Final scores: 4/3.5/3.5/3/2 = 3.20
Verdict: HELD
Largest discrepancy: Rebuilt documented end additions protrude beyond both ends of the outline/plinth in plan, so the footprint is too small for the full documented house.
footprintProblem: too-small
Shingle-sided front/rear additions at documented extents, basement casements with stone-arch lintels, water-table band, hipped front-addition roof, horizontal gable window and both chimneys now read and match photos. That fix creates the footprint overshoot, capping footprint fit.
