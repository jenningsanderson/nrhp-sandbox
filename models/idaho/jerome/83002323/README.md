---
nrhp_ref: '83002323'
name: Callen, Dick, House
state: idaho
county: jerome
city: Jerome
address: S of Jerome
gers_id: 0056a17c-34a7-4e36-9c95-6fe1aab239db
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.51797822500001
lat: 42.676790725000004
eave_height_m: 3.1
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002323.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002323.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002323
sculpt: sculpt.py
anchor:
  lon: -114.51797822500001
  lat: 42.676790725000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000044f1cfb128a15cc043554ca59f56454053978c6324a15cc0f689f2bb9f564540f993426a24a15cc0fa264d83a2564540b64df1b828a15cc0b332d06ba256454044f1cfb128a15cc043554ca59f564540
  bbox:
  - -114.5181105
  - 42.676747
  - -114.517846
  - 42.6768345
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002323 — Callen, Dick, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

One-story house approx 26x32 ft, shingled gable roof wide eaves exposed rafters, dark stained shingles in gables above one-story stone walls, outset approx three-quarter porch with slightly lower gable roof offset right on gable facade, enclosed with double-hung windows, concrete stoop to front door offset left of porch, coursed rubble walls, double-hung windows with narrow concrete lintels, full-width cinder-block addition approx 12 ft across rear. Photo: view from west, gable facade with porch right.

## Match decision

Nearest footprint 3.8 m from NRHP point but 21.7x9.7 m outline is far longer than documented house+porch+rear addition (approx 16.5 m); documented massing inset offset west toward the NRHP point, eastern outline not filled. Chosen 0056a17c-34a7-4e36-9c95-6fe1aab239db v4 score 36.2, dist 3.8 m,
area 201.6 m2, Overture release 2026-12-16.0. Anchor = footprint ring
vertex-mean (-114.5179782, 42.6767907), never the NRHP point
(-114.51804213999998, 42.676713187000075).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: documented-size blocks/roofs inset in the footprint where the
   outline is merged/oversize (frame u=east, v=north); no plinth filling.
2. Openings/features: documented bay rhythm, plain dark sash proud of walls
   on explicit outward normals, concrete lintel strips; no invented grids.
3. Refinement: bands, chimneys, porch/dormer/steps as documented;
   lettering not modelled.

Heights eave 3.1 m / total 5.6 m from documented dimensions
and photo proportion. Wall [0.28, 0.24, 0.2, 1], roof [0.3, 0.27, 0.24, 1],
accent [0.10, 0.14, 0.18, 1], texture stone (baseColorFactor white/default,
texture carries wall color).
Gaps: Exact porch enclosure bay count from photo only; rear addition fenestration plain.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 83002323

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

Scores: 3/3/2/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Model extent is about 17.1 m long, well beyond the documented 26x32 ft house plus 12 ft rear addition, stretching toward the 21.7x9.7 m too-big outline; enclosed three-quarter porch glazing/door arrangement is only approximated.
footprintProblem: too-big

Gable form, offset lower porch roof and rear addition are present, but side fenestration is generic, dark shingled gables are not distinct, and the west photo's porch window rhythm is not reproduced.

Fix round (stage-5): total extent compressed (porch and rear addition shortened toward documented 26x32 ft house + 12 ft rear), eastern merged-outline remainder demoted to 0.4 m plinth, porch glazing rhythm added on west/south/north, dark shingle gables darkened distinct from stone.

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Eastern demoted plinth still dominates plan (about 46 m2 slab-only vs 131 m2 building, total extent 20.6 m vs documented house/porch/rear addition), capping footprint fit.
footprintProblem: too-big

Re-judged candidate.gltf against Section 7 and the west photo: porch glazing rhythm on west/south/north and dark shingle gables distinct from stone are visible, and building extent compressed to about 15.5 m of roof, so the fix partly landed. The 0.4 m eastern plinth nevertheless remains a large beige slab in plan, the rear addition is a blank trim-tinted block, and no concrete stoop reads on the west front; footprint fit stays capped.
