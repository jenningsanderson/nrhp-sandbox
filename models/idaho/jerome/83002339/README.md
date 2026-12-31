---
nrhp_ref: '83002339'
name: Jerome First Baptist Church
state: idaho
county: jerome
city: Jerome
address: 1st Ave., E.
gers_id: 70e05b0e-ce27-4b85-905c-f6a46a8b62e3
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.51445057999999
lat: 42.72547629
eave_height_m: 5.6
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002339.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002339.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002339
sculpt: sculpt.py
anchor:
  lon: -114.51445057999999
  lat: 42.72547629
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000f189d063efa05cc0064ce0d6dd5c4540fbfd07fdf1a05cc03bd56bc4dd5c4540c02a72e3f1a05cc015cac2d7d75c454007167607e7a05cc0eb1c03b2d75c4540fb22a12de7a05cc08fed6b13dd5c4540112bed1eeaa05cc05964e025dd5c4540edc73725eaa05cc08e5dfd33de5c45409ed96443eda05cc08e5dfd33de5c45409ed96443eda05cc08fed6b13dd5c45405cb3f050efa05cc024db5438dd5c4540f189d063efa05cc0064ce0d6dd5c4540
  bbox:
  - -114.5147698
  - 42.7253325
  - -114.5141009
  - 42.7255311
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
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

# 83002339 — Jerome First Baptist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Tall one-story gable-roofed church approx 32x70 ft, high basement, corner building facing First Avenue East with long left wall paralleling North Buchanan Street, outset square tower approx two stories on front narrow dimension, main entrance double doors in high round-arched opening with sidelights and half-round transom, panel of three sash windows at mezzanine, tall round-arched louvered window in top third of tower, outset square corner columns higher than flat tower roof, shingled gable roof, six tall rectangular double-hung windows on left wall, concrete watercourses, Flemish rear gable, 1978 frame addition abutting right wall. Photo: view from southwest, stone tower, arched entry, nave left wall.

## Match decision

Point-in-footprint but outline 1063 m2 / 54.8x22.0 m merges historic church with 1978 addition; documented 9.8x21.3 m church+tower inset at west/north toward NRHP point, addition omitted, outline not filled. Chosen 70e05b0e-ce27-4b85-905c-f6a46a8b62e3 v2 score 90.0, dist 0.0 m,
area 1063.5 m2, Overture release 2026-12-16.0. Anchor = footprint ring
vertex-mean (-114.5144506, 42.7254763), never the NRHP point
(-114.51463350899996, 42.72544508500005).
footprintProblem: merged

## Model / stages / palette / heights

1. Massing: documented-size blocks/roofs inset in the footprint where the
   outline is merged/oversize (frame u=east, v=north); no plinth filling.
2. Openings/features: documented bay rhythm, plain dark sash proud of walls
   on explicit outward normals, concrete lintel strips; no invented grids.
3. Refinement: bands, chimneys, porch/dormer/steps as documented;
   lettering not modelled.

Heights eave 5.6 m / total 10.5 m from documented dimensions
and photo proportion. Wall [0.31, 0.27, 0.22, 1], roof [0.35, 0.32, 0.29, 1],
accent [0.10, 0.14, 0.18, 1], texture stone (baseColorFactor white/default,
texture carries wall color).
Gaps: Louver/arch glazing plain dark; plaque lettering not modelled; rear Flemish gable simplified.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 83002339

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

Scores: 4/3/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Outline (54.8x22.0 m, 1063 m2) merges the historic 32x70 ft church with the 1978 addition, so the inset church/tower placement is approximate and footprint fit is capped; round-arched entry and louvered tower window render as rectangles.
footprintProblem: too-big

Outset square tower with corner columns, mezzanine three-window panel, gabled nave and six tall side windows match the southwest photo and Section 7; sidelights/transom, Flemish rear gable and concrete courses are simplified.

Fix round (stage-5): round-arched entry fan with trim arch ring, sidelights added, tower window given arched top and louver slats, Flemish stepped rear gable added, 1978-addition remainder east demoted to 0.45 m plinth.

Final scores: 4/4/3/3/2 = 3.20
Verdict: HELD
Largest discrepancy: Eastern 1978-addition plinth dominates plan (about 129 m2 slab-only vs 217 m2 building), so the demoted slab still caps footprint fit despite the improved church.
footprintProblem: too-big

Re-judged candidate.gltf against Section 7 and the southwest photo: round-arched entry fan with trim arch ring and sidelights, arched louvered tower window with slats, mezzanine three-window panel, six tall side windows and Flemish rear gable are visible, so the feature fix landed. The beige eastern slab is over half the building plan area, however, so footprint fit stays capped and the verdict remains held.
