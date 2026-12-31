---
nrhp_ref: '91000460'
name: Ream, William and Nora, House
state: idaho
county: bear-lake
city: Dingle
address: Dingle Rd. S of Ream Crockett Canal
gers_id: b1453d22-dae6-4324-b531-9a0d91450b68
overture_version: 2
status: finished
held_reason: null
lon: -111.266547875
lat: 42.202298375
eave_height_m: 7.0
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000460.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000460.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000460
sculpt: sculpt.py
anchor:
  lon: -111.266547875
  lat: 42.202298375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000000afe124c10d15bc0c0f68205e6194540f8c0334610d15bc0c7777302e41945406f6afbb20fd15bc01a76ce05e41945405d2d1cad0fd15bc0da0242ebe1194540f38299000dd15bc07bfa08fce1194540ffba89100dd15bc08462d0aee719454010069e7b0fd15bc00ceab69fe719454028486c770fd15bc03d748b0ae61945400afe124c10d15bc0c0f68205e6194540
  bbox:
  - -111.2666197
  - 42.202207
  - -111.2664186
  - 42.2023829
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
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

# 91000460 — Ream, William and Nora, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"two and one-half story Queen Anne-Colonial Revival facing west; central hip-roofed cube with two-story gabled side wings, one-story hipped ells front/rear, centered two-and-one-half story gabled front bay surrounded by hip-roofed porch, rear shed porch, south wing hip porch; first story rusticated pink sandstone veneer, upper wood frame round/square shingle siding, asphalt roof, four large sandstone chimneys, one-over-one sash, Doric porch columns, pedimented gables." Photo front bay/porch.

## Match decision

Only candidate within 400m: 23.6m from NRHP point, complex 8-vertex outline 16.6x19.4m area271.6m2 consistent with large symmetrical house; identity credible but offset point, hence unsure-match. Model inset, remainder plinth.
Anchor = footprint ring vertex-mean (-111.266547875, 42.202298375), never the NRHP point
(-111.266877035, 42.20242618100008).
footprintProblem: unsure-match

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing accent [0.10, 0.14, 0.18], proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers as
   documented; lettering not modelled. Two-tone split kept where documented.

Heights eave 7.0 m / total 10.6 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.72, 0.52, 0.44, 1], roof [0.4, 0.36, 0.34, 1],
accent [0.10, 0.14, 0.18, 1], texture ashlar; wall baseColorFactor left
white/default so the texture carries the colour; trim fixed cream.
Gaps: Upper shingle storey in roof material for two-tone split; semi-circular gable window replaced by paired sash per text.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 4/4/3/3/4 = 3.60
Verdict: PASS
Largest discrepancy: Upper shingle storey rendered in roof material; porch columns simplified
footprintProblem: none
Identity judged established despite the 23.6m point offset: it is the only candidate within 400m and its complex eight-vertex 272m2 outline matches the large central cube with gabled wings and ells. Facade shows stone first storey, shingled upper/gabled front bay, hip porch and sandstone chimneys as documented.
