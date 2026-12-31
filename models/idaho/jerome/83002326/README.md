---
nrhp_ref: '83002326'
name: Doughty, George V., House and Garage
state: idaho
county: jerome
city: Jerome
address: NE of Jerome
gers_id: 103e1604-456b-44e7-bd6c-c10fd77ab64f
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.479029
lat: 42.782462499999994
eave_height_m: 3.6
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002326.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002326.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002326
sculpt: sculpt.py
anchor:
  lon: -114.479029
  lat: 42.782462499999994
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000010b3976da79e5cc0205d6c5a29644540e5b7e864a99e5cc0205d6c5a29644540e5b7e864a99e5cc08d7bf31b2664454010b3976da79e5cc08d7bf31b2664454010b3976da79e5cc0205d6c5a29644540
  bbox:
  - -114.479089
  - 42.782413
  - -114.478969
  - 42.782512
publishable: false
footprint_problem: too-big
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

# 83002326 — Doughty, George V., House and Garage

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Residence: 1.5-story house with basement, shingled hipped roof, approx 30x48 ft, front on narrower dimension, full inset 8-ft porch across front, shed dormer centered above porch, corbelled red-brick chimney almost centered, wide enclosed eaves, single/paired windows with concrete lintels/lug sills, tapered square wooden porch columns. Garage approx 20x23 ft hipped roof to right and back, sliding frame door. Photo: house view from southwest, hip roof, porch columns, dormer.

## Match decision

Nearest footprint 25.0 m from point, 9.8x11.0 m / 107 m2, is the house (documented width 9.1 m; depth compressed from 14.6 m to outline); the 279 m2 outline to the north is merged fabric rejected. Garage on separate/merged fabric not modelled in this script. Chosen 103e1604-456b-44e7-bd6c-c10fd77ab64f v4 score 15.0, dist 25.0 m,
area 107.3 m2, Overture release 2026-12-16.0. Anchor = footprint ring
vertex-mean (-114.4790290, 42.7824625), never the NRHP point
(-114.47872680199998, 42.78265050500005).
footprintProblem: one-of-several

## Model / stages / palette / heights

1. Massing: documented-size blocks/roofs inset in the footprint where the
   outline is merged/oversize (frame u=east, v=north); no plinth filling.
2. Openings/features: documented bay rhythm, plain dark sash proud of walls
   on explicit outward normals, concrete lintel strips; no invented grids.
3. Refinement: bands, chimneys, porch/dormer/steps as documented;
   lettering not modelled.

Heights eave 3.6 m / total 6.6 m from documented dimensions
and photo proportion. Wall [0.36, 0.3, 0.25, 1], roof [0.33, 0.3, 0.27, 1],
accent [0.10, 0.14, 0.18, 1], texture stone (baseColorFactor white/default,
texture carries wall color).
Gaps: Depth compressed to footprint; garage not modelled; porch cinder-block walls simplified.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 83002326

Independent stage-3 judge (did not sculpt this model). Rendered
`rounds/stage-3.gltf` at four azimuths (45/135/225/315 degrees) with a
z-buffered renderer and compared against nomination Section 7 text and
Photos sheet in cache-tranche2-22, plus the match record in README.md.
Wall texture is not shown by the renderer; materials scored from glTF
material/texture assignments. Pass bar: mean>=3.5, no category<3,
footprint fit>=3; too-big/too-small/unsure-match/wrong-shape/wrong-building
cap footprint fit below 3.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Only the house is modelled: the documented 20x23 ft hipped-roof garage to the right/rear is omitted, and house depth is compressed from 48 ft to about 12.3 m to fit the 9.8x11.0 m outline 25.0 m from the point.
footprintProblem: one-of-several

Hipped roof, full inset front porch with columns, centred shed dormer and near-centred chimney match the southwest photo; side window count is generic and porch cinder-block walls are simplified. Mean remains below the 3.5 pass bar.

Fix round (stage-5): documented 20x23 ft hipped-roof garage added right/rear of house with wide sliding front door and side windows; house unchanged.

Final scores: 3/3/4/3/3 = 3.20
Verdict: HELD
Largest discrepancy: House depth remains compressed from documented 48 ft to fit the 9.8x11.0 m outline 25.0 m from the NRHP point, and the shed dormer is shallow against the southwest photo; mean below pass bar.
footprintProblem: one-of-several

Re-judged candidate.gltf against Section 7 and the southwest photo: the documented 20x23 ft hipped-roof garage is now present right/rear with wide sliding front door and side window, lifting features, and house hip roof, full inset porch with columns, centred dormer and chimney remain. Side fenestration is generic and dormer/chimney are undersized, so massing/openings/materials stay at 3 despite the completed house-plus-garage composition.

Fix round (stage-6): house depth restored toward the documented 48 ft (porch front to rear wall 14.1 m, was 11.0 m outline-compressed) with single/paired framed side windows spread along the depth and outset lug sills; shed dormer deepened/tallened with stone face, shingled cheeks and framed windows proud on the vertical face; porch parapet in wall material with coping; panelised sliding garage door; full-size corbelled chimney. Candidate = rounds/stage-6.gltf, reproduced by `python3 sculpt.py`.

Final scores: 4/4/4/3/2 = 3.40
Verdict: HELD
Largest discrepancy: Restoring documented depth makes the house overshoot the chosen 9.8x11.0 m footprint: low house extent is about 14.9 m front-to-rear, extending roughly 3.1 m past the outline's rear edge and 0.8 m past its front edge, so footprint fit is capped despite the documented 30x48 ft dimensions.
footprintProblem: too-big

Stage-6 fix verified in z-buffered texture-aware front/end/plan renders of candidate.gltf (= rounds/stage-6.gltf): house depth is restored toward 48 ft with framed single/paired side windows spread along it, the shed dormer is deeper/taller with a stone face and framed windows proud on the vertical face, the inset porch has columns and a coping-topped parapet, the hipped garage to the right/rear has a panelised sliding door and side window, and the chimney is fuller. The garage sitting outside the house outline is one-of-several and not itself a cap, but the house's own rear overshoot past the small outline is a too-big footprint fit, holding the model; materials stay at 3 for generic coursed texture and the non-red-brick chimney/cinder-block porch simplification.
