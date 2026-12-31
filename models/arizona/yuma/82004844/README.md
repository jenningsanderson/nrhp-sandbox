---
nrhp_ref: '82004844'
name: Ewing, Ruth, House
state: arizona
county: yuma
city: Yuma
address: 712 2nd Ave.
gers_id: a3e26932-0827-4782-9439-faa51e9e4561
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.62242042
lat: 32.71403423
eave_height_m: 3.3
total_height_m: 5.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004844.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004844.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004844
sculpt: sculpt.py
anchor:
  lon: -114.62242042
  lat: 32.71403423
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000ce9662fdd5a75cc066f09cd2665b40407a92cf86d7a75cc0d735b5c7665b40404af7297dd7a75cc0df60b9ef625b40400b5cc3b1d3a75cc07a53910a635b40407097fdbad3a75cc0e94482a9665b404039d78bfcd5a75cc0dd0c9299665b4040ce9662fdd5a75cc066f09cd2665b4040
  bbox:
  - -114.6225297
  - 32.7139568
  - -114.6222958
  - 32.7140754
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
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

# 82004844 — Ewing, Ruth, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 fix applied; awaiting re-judge (stage-3 judge verdict HELD; see JUDGE.md).

## Evidence

One-story concrete-block house, rectangular plan about 28ft wide x 60ft deep, front given additional 12ft width by porch extension beyond north wall, main body and porch extension covered by hipped elements one smaller than other, gable ventilator at transition of hips on front roof plane, porch on four concrete-block columns, faceted block resembling rusticated stone. Photo: porch columns, gable vent, stone walls. Nomination Text and Photos PDFs fetched to tranche cache-az2-3 and read/viewed (photo contact sheet). Mapillary not used.

## Match decision

Chosen GERS `a3e26932-0827-4782-9439-faa51e9e4561` v4, score 26.8, dist 13.2 m,
area 271.6 m², height 4.707360744476318, sources ['Microsoft ML Buildings'], name None.
assumptive nearest <=25m with matching road (2nd Ave); identity_held. South neighbour footprint is Riley House.
Anchor = footprint ring vertex-mean (-114.62242042, 32.71403423), never the NRHP point [-114.62216307199998, 32.71410607300004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.0×21.7 m frame (u at -89.1°, front E at +v);
   modelled main mass u -4.2..8.0, v -8.0..9.4 — openings placed on modelled
   walls, not the footprint bounding box, where the footprint is merged/oversize.
2. Openings/features: bay rhythm, doors and windows per nomination/photos.
3. Refinement: bands/cornices, porch/arcade/loggia, chimneys, parapets as documented; lettering not modelled.
5. Stage-5 fix (judge largest discrepancy): Main body cut to documented 28 ft width (8.53 m); the extra 12 ft is now an open porch extension beyond the north wall under its own smaller hip on block columns, and the gable ventilator dormer enlarged at the hip transition.

Heights eave 3.3 m / total 5.3 m from nomination dimensions, story count and
photo proportion. Palette wall [0.57, 0.49, 0.41, 1], roof [0.47, 0.43, 0.39, 1], texture stone.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — 82004844 Ewing, Ruth, House

Independent judge (not sculptor). Evidence: nomination Text/Photos from cache-az2-3
(Section 7/inventory description + photo), README match decision, candidate.gltf
render via pipeline/render_gltf_png.py, sculpt.py inspected only to confirm
features on the far side of the fixed isometric render. No sculpt.py edits.
Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/3/3/3/3 = 3.0
Verdict: HELD
Largest discrepancy: Modelled width (12.2 m) exceeds documented 28 ft + porch extension, and gable ventilator dormer barely reads on front hip
footprintProblem: none

## Critique
One-story hip-roofed block, smaller porch hip on four block columns, porch extension base and rusticated-stone palette match evidence. Front openings generic; faceted block texture not visible.

## Regression / detail check
Porch column count correct; dormer/vent is correct detail type, no spurious chimney/signage. Identity assumptive nearest with matching road.
Window/opening regularity checked against photo rhythm; silhouette details
(chimneys, dormers, signage, finials/statue-vs-spire) checked as noted above.

## Re-judge (stage-5, independent)

Final scores: 4/3/4/3/3 = 3.40
Verdict: HELD
Largest discrepancy: front openings generic, faceted rusticated-block texture not visible, identity assumptive nearest
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Independent re-judge (did not sculpt/fix): prior JUDGE.md + README, nomination photo/evidence from cache, candidate.gltf render via pipeline/render_gltf_png.py compared with rounds/stage-3.gltf render; far-side features checked against README stage-5 specification.

Critique: Main body cut to documented 28 ft width, extra 12 ft now open porch extension under smaller hip on block columns, gable ventilator dormer enlarged at hip transition. One-story hip composition matches evidence.

Regression/detail check: Vs stage-3: width/porch/ventilator corrections; ventilator is a dormer, openings regular.
