---
nrhp_ref: '92001568'
name: Groom Creek School
state: arizona
county: yavapai
city: Prescott
address: Senator Hwy. SE of Prescott, Prescott NF
gers_id: 92e05214-14bb-4360-a06e-2bf9e407ad4f
overture_version: 2
status: finished
held_reason: null
lon: -112.4347032
lat: 34.47073875
eave_height_m: 3.8
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001568.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001568.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001568
sculpt: sculpt.py
anchor:
  lon: -112.4347032
  lat: 34.47073875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000052222ea5d31b5cc0ba974572433c41409384e920d41b5cc0d3e58354403c414066998fb5d01b5cc0049e6ae33e3c41402437d439d01b5cc0ea4f2c01423c414052222ea5d31b5cc0ba974572433c4140
  bbox:
  - -112.4348223
  - 34.4706692
  - -112.4345841
  - 34.4708083
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 4.0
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

# 92001568 — Groom Creek School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1936/37 Groom Creek School: 1-classroom uncoursed native granite fieldstone, NPS Rustic, end-gable rectangular 26x54 ft, cross-gable entry 7x10 ft on tapered granite pillars offset on south front, corrugated steel roof over wood shingles, exposed rafter tails, paired 4/4 windows 3x6 ft on south classroom and west auditorium walls, single stone chimney at rear. Photo p.1 viewed.

## Match decision

Chosen GERS `92e05214-14bb-4360-a06e-2bf9e407ad4f` v2, score 55.1, dist 6.8 m,
area 214.5 m², sources OpenStreetMap, Microsoft ML Buildings. score 55.1, 6.8m, name 'Groom Creek Schoolhouse', 214m2; footprint larger than 26x54ft plan (porch/overhang), main block inset inside outline.
Margin vs next listed candidate score: 47.4. Anchor = footprint ring
vertex-mean (-112.4347032, 34.47073875), never the NRHP point [-112.43472729899997, 34.470858226000075].
Identity flag: awaiting judge.

## Model / stages / palette / heights

1. Massing: footprint-rooted sub-block(s) on footprint axes (u at -14°),
   roof form per nomination; cross-gable/porch volumes kept as separate
   intersecting/attached volumes where documented, not collapsed to bbox.
2. Openings/features: bay rhythm, doors and windows on modelled walls only.
3. Refinement: parapets/bands, porches attached and legible, chimneys/dormers
   only where evidenced, signage band where documented (lettering not modelled).

Heights eave 3.8 m / total 6.0 m from nomination
stories/dimensions and photo proportion. Palette wall [0.48, 0.42, 0.38, 1], roof
[0.62, 0.64, 0.66, 1], accent [0.3, 0.22, 0.16, 1], texture ashlar — from documented
materials, not generic tan. Gaps/inference flagged in held_reason and match
decision; unseen elevations follow documented rhythm. Mapillary not used —
NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 92001568

Scores: 4/3.5/4/4/3.5 = 3.80
Verdict: PASS
Largest discrepancy: model is longer than the documented 26x54 ft plan and paired 4/4 windows are spaced as singles rather than true pairs
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Judge did not sculpt this building. Evidence: nomination Text Section 7 / README evidence summary and Photos PDF page image from cache-az5-3, compared with a fresh render of candidate.gltf (pipeline/render_gltf_png.py) and the sculpt geometry/opening placement. Front elevations on the far side of the isometric render were verified from geometry, not penalised for viewpoint.

Critique: End-gable stone school massing, offset cross-gable entry porch on tapered/stepped stone pillars, corrugated-grey roof, stone chimney and regular classroom windows match evidence. Ashlar/stone palette appropriate; exposed rafter tails only hinted by eave band.

Regression/detail check: Windows regular, chimney/dormer distinction correct (no dormer invented), porch pillars evidence-based. No complexity without evidence.
