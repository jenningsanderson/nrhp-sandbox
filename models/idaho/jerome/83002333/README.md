---
nrhp_ref: '83002333'
name: Mandl, Joseph, House
state: idaho
county: jerome
city: Jerome
address: 800 N. Fillmore St.
gers_id: f2c25be6-d9af-4862-a9aa-1731f7e4e53e
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.5087717
lat: 42.73118215
eave_height_m: 3.5
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002333.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002333.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002333
sculpt: sculpt.py
anchor:
  lon: -114.5087717
  lat: 42.73118215
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e19e42098ea05cc07062a307995d4540aa4e626b91a05cc0236937fa985d4540cdb1176591a05cc0d1483ab9955d45400502f8028ea05cc01f42a6c6955d4540e19e42098ea05cc07062a307995d4540
  bbox:
  - -114.5088757
  - 42.7311317
  - -114.5086677
  - 42.7312326
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002333 — Mandl, Joseph, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1.5-story lava-rock residence 30x38 ft, full basement, lateral shingled roof, roof overhangs full porch on west, centered gabled dormers south and north, centered brick chimney, dark red shingles on gables/dormers, one-story bay offset left of center on north with three-panel window and shingled pent roof, two windows in each gable, two small horizontal windows in each dormer, full west porch stone walls concrete coping enclosed with dark red siding and nine-pane window panels, recessed entrance, small shed frame addition north. Photo: view from southwest, south dormer, enclosed west porch.

## Match decision

Nearest footprint 0.9 m from point but 17.1x11.2 m / 185 m2 vs documented 9.1x11.6 m house+porch; documented massing inset, outline not filled. Chosen f2c25be6-d9af-4862-a9aa-1731f7e4e53e v4 score 39.1, dist 0.9 m,
area 185.4 m2, Overture release 2026-12-16.0. Anchor = footprint ring
vertex-mean (-114.5087717, 42.7311822), never the NRHP point
(-114.50872673699996, 42.73112476400007).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: documented-size blocks/roofs inset in the footprint where the
   outline is merged/oversize (frame u=east, v=north); no plinth filling.
2. Openings/features: documented bay rhythm, plain dark sash proud of walls
   on explicit outward normals, concrete lintel strips; no invented grids.
3. Refinement: bands, chimneys, porch/dormer/steps as documented;
   lettering not modelled.

Heights eave 3.5 m / total 6.6 m from documented dimensions
and photo proportion. Wall [0.34, 0.29, 0.24, 1], roof [0.3, 0.24, 0.22, 1],
accent [0.10, 0.14, 0.18, 1], texture stone (baseColorFactor white/default,
texture carries wall color).
Gaps: Enclosed porch glazing plain panels; bay simplified.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 83002333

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

Scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Footprint is 17.1x11.2 m/185 m2 versus the documented 30x38 ft house plus west porch, with model extent about 15.4 m, so placement/extent inside the too-big outline is unverified; centred brick chimney is reduced to a flat cap.
footprintProblem: too-big

Lateral roof, centred gabled dormers north/south with paired horizontal windows, north bay with pent roof and dark-red enclosed west porch match the southwest photo in broad form; nine-pane porch panels and dark-red shingled gables are simplified.

Fix round (stage-5): extent compressed (west porch shortened, western remainder demoted to 0.4 m plinth), centred brick chimney widened/rooted lower, porch panels given nine-pane mullion crosses, gables/dormers/porch dark-red shingle colour strengthened.

Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Centred gabled dormers north/south read as windows sunk flush in the roof slope with boxy mushroom cheeks from east/west, not as protruding gabled dormers in the southwest photo.
footprintProblem: merged

Re-judged candidate.gltf against Section 7 and the southwest photo: west porch panels now carry mullion crosses, dark-red shingle colour on gables/dormers/porch is strengthened, chimney is widened/rooted, and the western plinth is a modest strip (slab-only about 16% of building plan), lifting the footprint cap to merged. Dormer form, plain sash and uniform dark-red roof keep massing/openings/materials at 3.
