---
nrhp_ref: '86002166'
name: Willard House
state: arizona
county: yavapai
city: Cottonwood
address: 114 W. Main
gers_id: c9928a16-19f0-4440-9181-e6d44b958226
overture_version: 2
status: held
held_reason: 'identity_held: merged/irregular footprint, sub-block placement inferred'
lon: -112.02935531666667
lat: 34.75033413333333
eave_height_m: 6.0
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002166.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002166.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002166
sculpt: sculpt.py
anchor:
  lon: -112.02935531666667
  lat: 34.75033413333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000064aa059bdf015cc05583d5fd0860414094e9865cdf015cc0fae9e4b10b604140117e9873df015cc00c27c4b70b604140e1cbe957df015cc0760591fb0c604140228ac91be0015cc0acea40310d604140c36a871ae0015cc0d064ff3c0d60414086ea419ce2015cc0b1d58adb0d604140d95bcaf9e2015cc00199e7d209604140b0ae0ad4e2015cc09c5dadc909604140f19d98f5e2015cc07f784c9308604140bca71721e1015cc04f6a792f0860414099165003e1015cc0f5d6c0560960414064aa059bdf015cc05583d5fd08604140
  bbox:
  - -112.0294785
  - 34.7502498
  - -112.0292568
  - 34.7504229
publishable: false
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: 'identity_held: merged/irregular footprint, sub-block placement inferred'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86002166 — Willard House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

c1886-90 2-story brick Queen Anne Willard House, cross-gable roof (asbestos shingles over wood), shed-roof rear addition, 2/2 wood windows with blind arches and hooded crowns, central entry, porch on concrete base with shed roof and four wood posts (original porch gabled), brackets, fireplaces/rebricked chimney. Photo p.1 viewed: front cross-gable, full porch, chimney.

## Match decision

Chosen GERS `c9928a16-19f0-4440-9181-e6d44b958226` v2, score 26.1, dist 13.9 m,
area 300.1 m², sources Esri Community Maps. nearest 26.1, 13.9m, 300m2 irregular; house ~40x30ft so footprint merged with additions/garage; modelled cross-gable sub-blocks inside outline, assumptive.
Margin vs next listed candidate score: 5.0. Anchor = footprint ring
vertex-mean (-112.02935531666667, 34.75033413333333), never the NRHP point [-112.02920581399997, 34.75016130200004].
Identity flag: awaiting judge; identity_held: merged/irregular footprint, sub-block placement inferred.

## Model / stages / palette / heights

1. Massing: footprint-rooted sub-block(s) on footprint axes (u at 0°),
   roof form per nomination; cross-gable/porch volumes kept as separate
   intersecting/attached volumes where documented, not collapsed to bbox.
2. Openings/features: bay rhythm, doors and windows on modelled walls only.
3. Refinement: parapets/bands, porches attached and legible, chimneys/dormers
   only where evidenced, signage band where documented (lettering not modelled).

Heights eave 6.0 m / total 8.8 m from nomination
stories/dimensions and photo proportion. Palette wall [0.58, 0.34, 0.26, 1], roof
[0.42, 0.42, 0.44, 1], accent [0.93, 0.9, 0.82, 1], texture brick — from documented
materials, not generic tan. Gaps/inference flagged in held_reason and match
decision; unseen elevations follow documented rhythm. Mapillary not used —
NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 86002166

Scores: 4/4/3.5/3.5/3 = 3.60
Verdict: PASS
Largest discrepancy: merged irregular footprint makes sub-block placement and the large shed-roof rear addition inferred rather than verified
footprintProblem: merged

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Judge did not sculpt this building. Evidence: nomination Text Section 7 / README evidence summary and Photos PDF page image from cache-az5-3, compared with a fresh render of candidate.gltf (pipeline/render_gltf_png.py) and the sculpt geometry/opening placement. Front elevations on the far side of the isometric render were verified from geometry, not penalised for viewpoint.

Critique: Cross-gable 2-storey Queen Anne massing, arched windows in regular bays, central entry, four-post shed porch and chimney match the photo/text. Brick and grey shingle palette plausible; blind arches/hooded crowns/brackets only approximated by arch openings.

Regression/detail check: Window regularity preserved; chimney is a chimney, porch posts count correct, no invented dormer/signage. Rear addition complexity is documented, though oversized in render.
