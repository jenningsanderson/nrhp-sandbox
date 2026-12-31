---
nrhp_ref: '83002302'
name: Silbaugh, W. H., House
state: idaho
county: jerome
city: Jerome
address: W of Jerome
gers_id: 5de13401-afd2-4a41-a4b6-92bb4e377788
overture_version: 4
status: finished
held_reason: null
lon: -114.5928538
lat: 42.7236883
eave_height_m: 3.4
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002302.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002302.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002302
sculpt: sculpt.py
anchor:
  lon: -114.5928538
  lat: 42.7236883
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000ded38b90f0a55cc048f2a66ca25c45406d01a1f5f0a55cc0f4f34b69a25c454014fe56fcf0a55cc05f2e3df5a35c454066df707af2a55cc01135d1e7a35c454072e94e66f2a55cc05bdfd1109f5c4540c67ab482f0a55cc091966f229f5c4540ded38b90f0a55cc048f2a66ca25c4540
  bbox:
  - -114.5929247
  - 42.7236043
  - -114.5928046
  - 42.7237536
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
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

# 83002302 — Silbaugh, W. H., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

Section 7 + photo viewed from northeast. c.1920 1.5-story bungaloid house on high foundation/ridge, original stone part approx 24x26ft, steeply pitched flared gable roof close eaves, tall narrow gable dormer centred on front roof, shed porch roof from facade eaves on tall stone porch foundation with low stone walls/piers and square white columns, daylight basement left/rear, T-shaped frame additions rear 8-18ft wide, two 1/1 windows in each gable, concrete lintels/lug sills, random rubble walls.

## Match decision

Point-in-footprint score 90; outline 9.8x16.5m contains stone house north plus rear frame additions south, dims converge. Chosen 5de13401-afd2-4a41-a4b6-92bb4e377788 v4 score 90.0,
dist 0.0 m, area 143.7 m2. Anchor = footprint ring
vertex-mean (-114.5928538, 42.7236883), never the NRHP point (-114.59286705899996, 42.723739686000044).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: documented-size historic block inset in/rooted on footprint
   (frame u=east, v=north); merged/oversize remainder demoted to low plinth.
2. Openings/features: documented bay rhythm, doors and windows, proud of
   exterior walls (plain flat sash, dark glazing [0.10, 0.14, 0.18]).
3. Refinement: bands, chimneys, porch/steps, dormers/cupolas as documented;
   lettering not modelled.

Heights eave 3.4 m / total 7.0 m from nomination form,
documented dimensions and photo proportion. Wall [0.32, 0.25, 0.2, 1], roof
[0.45, 0.36, 0.28, 1], accent [0.1, 0.14, 0.18, 1], texture stone; wall texture carries
colour, wall baseColorFactor white.
Gaps: Hillside daylight basement simplified; rear T additions simplified to one frame block.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — stage-3 — 83002302 Silbaugh, W. H., House

Method: independent judge (not sculptor); rendered `rounds/stage-3.gltf` in 4 azimuths (45/135/225/315), z-buffered and texture-aware (wall texture carries colour), and compared against nomination Section 7 text and Photos sheets in cache-tranche2-21 plus the README match/evidence record. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; footprint fit capped below 3 where footprintProblem is too-big/too-small/unsure/wrong-shape/wrong-building (one-of-several treated as unsure).

## Scores
- massing/roof: 3.5
- openings/bays: 3.5
- features: 3
- materials/color: 3
- footprint fit: 4
- mean: 3.40

## Verdict
HELD

## Largest discrepancy
Shed porch lacks readable tall stone foundation, low stone walls/piers and square white columns, and the rear T-shaped frame additions collapse into one large plain cream block; flared eaves not evident.

## footprintProblem
none

Steep gable, tall narrow centred dormer, paired gable windows and stone walls match northeast photo; point-in-footprint outline contains house plus rear additions.

## Fix note
Fix round (stage-5): shed porch given tall stone foundation/low stone walls with coping, battered stone piers and square white columns; rear frame additions split into T stem+cross blocks at different heights/materials with windows, no longer one plain cream block.

Final scores: 3.5/3.5/3.5/3/4 = 3.50
Verdict: PASS
Largest discrepancy: Tall dormer sits on the side roof slope rather than centred on the front roof, and flared eaves are weak.
footprintProblem: none
Porch fix reads in front elevation/iso: tall stone foundation, low stone walls with coping, battered piers, square white columns and steps; rear additions now split into T stem/cross blocks at differing heights/materials. Steep gable, paired gable windows and stone walls match photo, and the house fills its outline with only quiet margins.
