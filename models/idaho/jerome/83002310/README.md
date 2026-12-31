---
nrhp_ref: '83002310'
name: Van Wagener, Jacob B., Barn
state: idaho
county: jerome
city: Jerome
address: SE of Jerome
gers_id: 6608682c-01ed-4a7e-8dab-d2ef02efcf4d
overture_version: 2
status: held
held_reason: held pending review
lon: -114.4448184
lat: 42.6814579
eave_height_m: 6.4
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002310.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002310.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002310
sculpt: sculpt.py
anchor:
  lon: -114.4448184
  lat: 42.6814579
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000082734694769c5cc063d4b5f63e574540b6662b2f799c5cc009d16bfd3e574540a440553b799c5cc06e45ac0f35574540a6ed04a0769c5cc032891f083557454082734694769c5cc063d4b5f63e574540
  bbox:
  - -114.4448994
  - 42.6813059
  - -114.4447375
  - 42.6816098
publishable: false
footprint_problem: none
quality:
  verdict: null
  score: null
  scores_massing_openings_features_materials_footprint: null
  footprint_fit: null
  held_reason: held pending review
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002310 — Van Wagener, Jacob B., Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

Section 7 + photos viewed (northeast with silo; southwest/south gable). 1912 barn 40x110ft long way north-south, gambrel roof decorative asbestos shingles, MOUNTAIN VIEW RANCH painted on facade roof (lettering not modelled), unpainted shiplap south gable above tall two-story stone wall, north gable stone to peak, 1912 concrete panel south wall, north hay door concealed by silo, two sash windows south gable, two louvered cupolas with gable roofs on ridge, centred sliding X-braced doors opposite on long walls with banked driveways, large east second-story door opening, bank-barn basement stalls/driveway, cement sills/caps.

## Match decision

Point-in-footprint score 90; outline 13.2x33.6m vs documented 12.2x33.5m, identity verified. Chosen 6608682c-01ed-4a7e-8dab-d2ef02efcf4d v2 score 90.0,
dist 0.0 m, area 436.0 m2. Anchor = footprint ring
vertex-mean (-114.4448184, 42.6814579), never the NRHP point (-114.44474755499999, 42.68140415600004).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: documented-size historic block inset in/rooted on footprint
   (frame u=east, v=north); merged/oversize remainder demoted to low plinth.
2. Openings/features: documented bay rhythm, doors and windows, proud of
   exterior walls (plain flat sash, dark glazing [0.10, 0.14, 0.18]).
3. Refinement: bands, chimneys, porch/steps, dormers/cupolas as documented;
   lettering not modelled.

Heights eave 6.4 m / total 10.6 m from nomination form,
documented dimensions and photo proportion. Wall [0.26, 0.21, 0.18, 1], roof
[0.55, 0.5, 0.44, 1], accent [0.1, 0.14, 0.18, 1], texture stone; wall texture carries
colour, wall baseColorFactor white.
Gaps: Roof lettering not modelled; silo modelled at north gable as photographed though not in nomination text.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — stage-3 — 83002310 Van Wagener, Jacob B., Barn

Method: independent judge (not sculptor); rendered `rounds/stage-3.gltf` in 4 azimuths (45/135/225/315), z-buffered and texture-aware (wall texture carries colour), and compared against nomination Section 7 text and Photos sheets in cache-tranche2-21 plus the README match/evidence record. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; footprint fit capped below 3 where footprintProblem is too-big/too-small/unsure/wrong-shape/wrong-building (one-of-several treated as unsure).

## Scores
- massing/roof: 4
- openings/bays: 3.5
- features: 3
- materials/color: 3
- footprint fit: 4
- mean: 3.50

## Verdict
PASS

## Largest discrepancy
Gambrel roof is smoothed toward a rainbow profile, louvered cupolas read as small bumps, X-braced sliding doors and MOUNTAIN VIEW RANCH roof lettering are absent.

## footprintProblem
none

40x110ft long barn, silo at north gable, shiplap gable over tall stone wall, opposite sliding doors and paired south sash match photos; point-in-footprint outline 13.2x33.6m vs documented 12.2x33.5m.
