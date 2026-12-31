---
nrhp_ref: '100004443'
name: Faubus, Orval E. , House
state: arkansas
county: madison
city: Huntsville
address: 640 Governors Rd.
gers_id: 30067814-bce8-4601-a834-85b1f8bf1f7b
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -93.72675112
lat: 36.08687658
eave_height_m: 4.6
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004443.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004443.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004443
sculpt: sculpt.py
anchor:
  lon: -93.72675112
  lat: 36.08687658
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000015000000525447d8816e57c0fe8980f91a0b424011902fa1826e57c01c2d62331b0b424023e7b3f2816e57c08455ab65210b42409b0f19a07e6e57c0558f8f71200b4240e97e4e417e6e57c0296096d1230b424023a534f6806e57c0f3bc6598240b42403b5dcc85806e57c0aafef796280b42408df3925a836e57c0d9960167290b424046a055c1836e57c02ee983c0250b4240c892dedc846e57c09380e211260b424098816f3f856e57c0e800778f220b424087d4fe18846e57c0306bbd3a220b4240757d7ac7846e57c0c84274081c0b4240b6f63e55856e57c0b02eb8301c0b424062821abe856e57c065897379180b42405df3f45b856e57c0a017ee5c180b424050172994856e57c08f56105e160b424069a7e672836e57c0d76432c1150b42407583b23a836e57c0e82510c0170b4240eda2433b826e57c0530a1577170b4240525447d8816e57c0fe8980f91a0b4240
  bbox:
  - -93.726913
  - 36.0866014
  - -93.726456
  - 36.087201
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100004443 — Faubus, Orval E. , House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1967 E. Fay Jones Modern Organic house, 7356 sq ft, 214ft east elevation, stone column/post-and-beam, mahogany plywood, fieldstone, floor-to-ceiling glass, jumbo wood shake deep-eave hip roofs, two-story north and south segments with massive fieldstone chimney stacks and triangular glazed gable ends, long central unit, east four-car shelter (carport) on stone columns, 8x30ft cantilevered catwalk west over bluff, master-bedroom hip protrusion south. Frame u=north-ish, front east=-v. Section 7 read; text-led (69pp nomination).
NPS Photos PDF fetched cache-first is a 1.9KB placeholder PNG (not digitized as separate photos); nomination Text PDF Section 7 read, photo pages in Text PDF viewed where noted. Mapillary not used.

## Match decision

30067814 score 90.0 point-in-footprint, 1223.5m2, 65.4x37.1m - oversize vs 683m2 floor area because footprint merges car shelter/terraces/catwalk; modelled house masses inside frame. Identity confident, footprint merged/complex.
Chosen GERS `30067814-bce8-4601-a834-85b1f8bf1f7b` v4, score 90.0, dist 0.0 m, area 1223.5 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-93.72675112, 36.08687658), never the NRHP point (-93.72675264599997, 36.08701335600006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 65.4×37.1 m frame (u at 79.8°), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented; lettering not modelled.

Heights eave 4.6 m / total 7.8 m from story count and text/photo proportion.
Palette wall [0.42, 0.3, 0.2, 1] roof [0.36, 0.28, 0.2, 1] accent [0.55, 0.52, 0.48, 1], texture mahogany plywood / fieldstone.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — madison/100004443

Independent judge: separate agent e367586c-dea9-4e73-bcf1-fa9544d30c95 (not the sculptor). Evidence: nomination Section 7 text from cache-lee-madison, Text-PDF photo pages where rendered (Photos PDFs are placeholders), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py/README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 2/3/3/3/2 = 2.6
Verdict: HELD
Largest discrepancy: long central unit and two-story north/south segments are documented as gabled (perpendicular gables with triangular glazed gable ends) but modelled as hip roofs, losing the defining silhouette
footprintProblem: merged

214 ft east elevation, floor-to-ceiling glass rhythm, mahogany/fieldstone palette, deep-eave shake roofs, east car shelter, south master-bedroom protrusion, west catwalk and end stone walls are all attempted. Double massive fieldstone chimney stacks are reduced to small interior boxes, triangular glazing absent, glass/mahogany panel alternation generic. Identity: point-in-footprint confident, footprint merged with car shelter/terraces/catwalk (1223 m2).

Regression/detail check: stage-1 to stage-3 comparison shows no window-regularity regression (openings remain regular rectangles); silhouette details checked against Section 7/photos — chimneys, dormers, signage/inscription bands, balconies, turret/finial and porch forms as noted above; complexity added beyond evidence is flagged in the critique where present. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
