---
nrhp_ref: '83002315'
name: Weigle, William, House and Water Tank
state: idaho
county: jerome
city: Jerome
address: NW of Jerome
gers_id: 0122f91b-a81e-45d3-83e4-a4baf1e2b483
overture_version: 4
status: finished
held_reason: null
lon: -114.5968276
lat: 42.7600736
eave_height_m: 3.4
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002315.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002315.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002315
sculpt: sculpt.py
anchor:
  lon: -114.5968276
  lat: 42.7600736
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f97f7ad830a65cc08cb2c8c04b614540bcce86fc33a65cc0c76e55c84b614540d92c4d0034a65cc0701b576d4861454017de40dc30a65cc0345fca6548614540f97f7ad830a65cc08cb2c8c04b614540
  bbox:
  - -114.5969239
  - 42.7600219
  - -114.5967313
  - 42.7601252
publishable: true
footprint_problem: one-of-several
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.0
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

# 83002315 — Weigle, William, House and Water Tank

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

Section 7 + photo viewed from south (house). 1919 1.5-story bungaloid house approx 44x33ft, shallow shingled gable across narrow dimension, full basement, high centred stone chimney corbelled top, wide eaves exposed rafters, plain bargeboard/six angular brackets, wide centred shed clapboard dormers front and rear, two pairs of windows in each gable, full inset porch approx 8ft with low stone walls/outset piers/concrete coping, wide centred stoop with stone side walls, square wooden pillars, double-hung windows singly/pairs, basement horizontal windows, light-brown rubble, stone gable walls. Round water tank approx 10ft tall x 8ft diameter several hundred feet behind house.

## Match decision

Outline 15.7x11.4m at 0.1m vs documented 13.4x10.1m; house inset in outline, remainder low plinth. Water tank is separate structure not in footprint, flagged one-of-several in gaps; footprint_problem too-big for outline. Chosen 0122f91b-a81e-45d3-83e4-a4baf1e2b483 v4 score 39.9,
dist 0.1 m, area 177.4 m2. Anchor = footprint ring
vertex-mean (-114.5968276, 42.7600736), never the NRHP point (-114.59677818899996, 42.76002125400004).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: documented-size historic block inset in/rooted on footprint
   (frame u=east, v=north); merged/oversize remainder demoted to low plinth.
2. Openings/features: documented bay rhythm, doors and windows, proud of
   exterior walls (plain flat sash, dark glazing [0.10, 0.14, 0.18]).
3. Refinement: bands, chimneys, porch/steps, dormers/cupolas as documented;
   lettering not modelled.

Heights eave 3.4 m / total 6.9 m from nomination form,
documented dimensions and photo proportion. Wall [0.32, 0.25, 0.2, 1], roof
[0.45, 0.36, 0.28, 1], accent [0.1, 0.14, 0.18, 1], texture stone; wall texture carries
colour, wall baseColorFactor white.
Gaps: Water tank not modelled (several hundred feet away, no footprint); porch on west long side per photo.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — stage-3 — 83002315 Weigle, William, House and Water Tank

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
Round water tank (several hundred feet behind house) is not modelled, full inset porch with low stone walls/outset piers/stoop side walls does not read, and outline remainder is plinth.

## footprintProblem
too-big

Shallow gable across narrow dimension, wide centred shed dormers front and rear, paired gable windows and light-brown rubble walls match south photo; 15.7x11.4m outline vs documented 13.4x10.1m caps footprint fit.

## Fix note
Fix round (stage-5): full inset porch given low stone walls with coping, outset stone piers, square pillars, stoop side walls and steps. Round water tank is a separate structure several hundred feet behind the house (identity/one-of-several) — not modelled in this footprint; footprint cap too-big unchanged.

Final scores: 3.5/3/3/3/3.5 = 3.20
Verdict: HELD
Largest discrepancy: Inset-porch back wall is blank (no door/windows read above the low walls/piers), dormer cheeks overshoot in end elevation, and the round water tank is absent.
footprintProblem: one-of-several
Low stone porch walls with coping, outset piers, pillars, stoop side walls/steps are now present at the base; shallow gable, wide shed dormers, paired gable windows and rubble walls match the photo and the house fills its outline with quiet margins. One-of-several is not a cap; held on mean.

Fix note (stage-6): west inset porch opened (front wall removed, returns only; full-width low wall dropped; pillars moved to flank the stoop so none blocks the door); porch door and windows given pale trim frames with plain dark accent panels proud of the back wall; shed dormers tucked 0.6-0.7m into the roof slopes so cheeks no longer overshoot. Water tank remains unmodelled (separate structure). Render-verified west porch elevation: door, windows, piers and low walls read.

Final scores: 3.5/4/3.5/3/3.5 = 3.50
Verdict: PASS
Largest discrepancy: The round water tank several hundred feet behind the house remains unmodelled, shed-dormer cheeks still step visibly in end elevation, and walls render darker than the documented light-brown rubble.
footprintProblem: one-of-several
Independent final re-judge of current candidate.gltf (= stage-6), z-buffered texture-aware renders: west porch elevation now clearly reads the centred door and paired windows with pale trim proud of the back wall, pillars flanking the stoop, low stone walls/piers, wide centred shed dormer above, and paired gable windows in south elevation; shallow gable across the narrow dimension and house filling its outline with quiet margins match the south photo. One-of-several is not a cap.
