---
nrhp_ref: '83002316'
name: Webster, Archie, House
state: idaho
county: jerome
city: Jerome
address: West Ave. and W. Ave. B
gers_id: 33c4fba6-6f79-416c-af1f-8c11a0990967
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.5313876
lat: 42.7216
eave_height_m: 3.5
total_height_m: 7.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002316.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002316.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002316
sculpt: sculpt.py
anchor:
  lon: -114.5313876
  lat: 42.7216
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c96a042c03a25cc00fdcdcf3575c45406bdecc4301a25cc0b5d892fa575c45403555415601a25cc01bef33d3625c4540c9810d3e03a25cc074f27dcc625c4540c96a042c03a25cc00fdcdcf3575c4540
  bbox:
  - -114.5314479
  - 42.7214341
  - -114.5313272
  - 42.7217659
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002316 — Webster, Archie, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

Section 7 + photo viewed from northeast. c.1924 1.5-story bungalow lava residence approx 31ft wide x 50ft long, full high basement, shingled gable wide eaves oriented north-south, east roof overhangs full inset porch, large centred shed dormer from ridge front and rear with three double-hung windows, figure-four brackets dormers/gables, one-story rubble walls continuous with basement, larger rectangular quoins, dark raked mortar, wooden molding below shingled charcoal gables/dormer, exterior stone chimney offset left north wall, square outset stone porch piers/white square columns, centred stoop, concrete coping, flush concrete lintels, white window frames, small west concrete-block addition 8x6ft. Address West Ave/W Ave B, west side Avenue A at Avenue B.

## Match decision

Chosen strip outline 9.9x36.7m: width matches documented 9.4m, length merged southward; historic 15.2m inset at north end by NRHP point, south remainder low plinth, never filled. Rejected 16.9m-wide western neighbour by dims/orientation. Chosen 33c4fba6-6f79-416c-af1f-8c11a0990967 v4 score 31.2,
dist 8.8 m, area 348.2 m2. Anchor = footprint ring
vertex-mean (-114.5313876, 42.7216), never the NRHP point (-114.53138689899998, 42.72184542200006).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: documented-size historic block inset in/rooted on footprint
   (frame u=east, v=north); merged/oversize remainder demoted to low plinth.
2. Openings/features: documented bay rhythm, doors and windows, proud of
   exterior walls (plain flat sash, dark glazing [0.10, 0.14, 0.18]).
3. Refinement: bands, chimneys, porch/steps, dormers/cupolas as documented;
   lettering not modelled.

Heights eave 3.5 m / total 7.1 m from nomination form,
documented dimensions and photo proportion. Wall [0.2, 0.17, 0.15, 1], roof
[0.32, 0.3, 0.29, 1], accent [0.1, 0.14, 0.18, 1], texture stone; wall texture carries
colour, wall baseColorFactor white.
Gaps: Merged strip placement approximate north end; quoins simplified to corner boxes.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — stage-3 — 83002316 Webster, Archie, House

Method: independent judge (not sculptor); rendered `rounds/stage-3.gltf` in 4 azimuths (45/135/225/315), z-buffered and texture-aware (wall texture carries colour), and compared against nomination Section 7 text and Photos sheets in cache-tranche2-21 plus the README match/evidence record. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; footprint fit capped below 3 where footprintProblem is too-big/too-small/unsure/wrong-shape/wrong-building (one-of-several treated as unsure).

## Scores
- massing/roof: 4
- openings/bays: 3
- features: 3
- materials/color: 3
- footprint fit: 2
- mean: 3.00

## Verdict
HELD

## Largest discrepancy
Historic 15.2m house is placed at the north end of a merged 9.9x36.7m strip outline, leaving a dominant plinth tail; placement is approximate and quoins/figure-four brackets simplify away.

## footprintProblem
too-big

North-south gable, large centred shed dormers front/rear with three windows, inset porch piers/columns, offset stone chimney and dark lava walls with white frames match northeast photo.

## Fix note
Fix round (stage-5): corner quoin blocks and eave brackets added; historic house remains inset at north end of merged strip outline with south remainder as low plinth (footprint cap too-big, placement approximate — unchanged).

Final scores: 3.5/3/3.5/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Historic house sits at the north end of a long strip outline; the south plinth tail dominates plan and iso views and placement is approximate.
footprintProblem: too-big
Corner quoins and eave brackets now read, with north-south gable, large shed dormers, offset stone chimney and dark lava walls with white frames matching the photo. East inset-porch openings remain weak and the too-big cap stands.
