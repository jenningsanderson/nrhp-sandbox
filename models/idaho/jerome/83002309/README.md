---
nrhp_ref: '83002309'
name: Van Hook, Jay, Potato Cellar
state: idaho
county: jerome
city: Jerome
address: S of Jerome
gers_id: 29e0b7bc-ae8d-40ff-99d2-08c9c4ae1181
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.5190973
lat: 42.6969379
eave_height_m: 3.7
total_height_m: 4.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002309.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002309.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002309
sculpt: sculpt.py
anchor:
  lon: -114.5190973
  lat: 42.6969379
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000dcd1a4b93aa15cc0fa9cbb5d2f59454085f46ff236a15cc059d306712f594540b4a61e0e37a15cc0d03af4273b594540d6e3bed53aa15cc07104a9143b594540dcd1a4b93aa15cc0fa9cbb5d2f594540
  bbox:
  - -114.519216
  - 42.696758
  - -114.5189787
  - 42.6971178
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002309 — Van Hook, Jay, Potato Cellar

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

Section 7 + photo viewed from northeast. c.1922 long low earth-covered potato cellar approx 122ft long, stone end walls approx 58ft wide sloping from ground to about 12ft at centre, centred double wooden door about 8ft high in each end (drive-through), concrete lintel/jambs faced with planks, small personnel door cut in front door, small square four-pane vent near ground at extreme left/right of both end walls, random rubble with wide mortar joints, pole/wire/straw/dirt roof structure.

## Match decision

Outline 19.4x39.8m at 16.7m vs documented 17.7x37.2m; dims/orientation converge, earth mound inset in outline. Chosen 29e0b7bc-ae8d-40ff-99d2-08c9c4ae1181 v4 score 23.3,
dist 16.7 m, area 745.9 m2. Anchor = footprint ring
vertex-mean (-114.5190973, 42.6969379), never the NRHP point (-114.51893250999996, 42.697263391000035).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: documented-size historic block inset in/rooted on footprint
   (frame u=east, v=north); merged/oversize remainder demoted to low plinth.
2. Openings/features: documented bay rhythm, doors and windows, proud of
   exterior walls (plain flat sash, dark glazing [0.10, 0.14, 0.18]).
3. Refinement: bands, chimneys, porch/steps, dormers/cupolas as documented;
   lettering not modelled.

Heights eave 3.7 m / total 4.1 m from nomination form,
documented dimensions and photo proportion. Wall [0.32, 0.25, 0.2, 1], roof
[0.46, 0.43, 0.32, 1], accent [0.1, 0.14, 0.18, 1], texture stone; wall texture carries
colour, wall baseColorFactor white.
Gaps: Earth cover modelled as smooth mound; collapsing wall sections not modelled.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — stage-3 — 83002309 Van Hook, Jay, Potato Cellar

Method: independent judge (not sculptor); rendered `rounds/stage-3.gltf` in 4 azimuths (45/135/225/315), z-buffered and texture-aware (wall texture carries colour), and compared against nomination Section 7 text and Photos sheets in cache-tranche2-21 plus the README match/evidence record. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; footprint fit capped below 3 where footprintProblem is too-big/too-small/unsure/wrong-shape/wrong-building (one-of-several treated as unsure).

## Scores
- massing/roof: 3.5
- openings/bays: 3
- features: 3
- materials/color: 3
- footprint fit: 3
- mean: 3.10

## Verdict
HELD

## Largest discrepancy
Smooth olive earth mound swallows the documented random-rubble stone end walls: centred 8ft double doors read tiny and corner four-pane vents/concrete lintels are not legible at either end.

## footprintProblem
none

Long low drive-through mound proportions (19.4x39.8m outline vs documented 17.7x37.2m) and end doors match northeast photo; assumptive match (score 23.3, 16.7m) keeps footprint fit at 3.

## Fix note
Fix round (stage-5): earth mound inset from both ends and explicit stepped stone end walls added proud of mound, double doors widened, corner vents enlarged with concrete lintels over doors and vents.

Final scores: 3.5/3/3.5/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Centred double doors remain illegible against the very dark stepped stone end walls; only lintel bands and corner vent blocks read.
footprintProblem: none
Mound is now inset from both ends with explicit stepped stone end walls proud of it, widened doors and enlarged corner vents with concrete lintels, and long low drive-through proportions match the photo/outline. Held on mean because end openings still do not read and the mound remains smooth olive.

Fix note (stage-6): centred double doors and corner vents moved proud of the stepped stone end walls (they were buried inside the step boxes) with pale concrete/trim frames, plain dark accent panels and centre stile; stone texture lightened (WALL 0.32/0.25/0.20 -> 0.48/0.40/0.32, baseColorFactor stays white) so doors contrast. Render-verified north end elevation: double doors, lintel and corner vents read.

Final scores: 3.5/4/3.5/3/3 = 3.40
Verdict: HELD
Largest discrepancy: The smooth olive barrel mound and coursed brown stepped end walls still simplify the documented random-rubble stone ends sloping to about 12 ft at centre, and the match remains assumptive (16.7 m, score 23.3).
footprintProblem: none
Independent final re-judge of current candidate.gltf (= stage-6), z-buffered texture-aware renders: both north and south end elevations now clearly read centred double doors with centre stile, pale concrete lintels/trim and corner vents proud of the lightened stepped stone end walls, and the long low drive-through proportions (19.4x39.8 m outline vs documented 17.7x37.2 m) match the northeast photo. Held on mean for mound/end-wall materials and footprint confidence, not openings.
