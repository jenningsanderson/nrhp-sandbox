---
nrhp_ref: '87002494'
name: Kenwill Apartments
state: arizona
county: yavapai
city: Prescott
address: 119--127 E. Goodwin St.
gers_id: 69bde92c-654a-4ce6-b62a-e4ccd8ad348b
overture_version: 2
status: finished
held_reason: null
lon: -112.46777026363635
lat: 34.539657299999995
eave_height_m: 7.0
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002494.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002494.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002494
sculpt: sculpt.py
anchor:
  lon: -112.46777026363635
  lat: 34.539657299999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000017000000b5e1b034f01d5cc0306244471745414055c26e33f01d5cc0e8af462c184541409c82a1b3f11d5cc0652d4f31184541407e0a3664f21d5cc0236cd33318454140ee1b04c2f31d5cc0a0e9db381845414071b504cff31d5cc00bd9d4d40d454140f5c76aa9f21d5cc0b7da79d10d454140cb48bda7f21d5cc06fe0c4460f454140b4f281d3f11d5cc01ce269430f454140e99216d3f11d5cc0759dfccc0f454140fca71b28f01d5cc063601dc70f454140b5caa722f01d5cc0ea7937161445414097e2aab2ef1d5cc0c0fa891414454140c16158b4ef1d5cc067599cd6124541407a2b5ca0ee1d5cc0145b41d31245414050acae9eee1d5cc0f07e260c14454140d4484be5ed1d5cc03140a2091445414033688de6ed1d5cc085a059c812454140454ce4ddec1d5cc032a2fec4124541401ccd36dcec1d5cc0cc327a2414454140f9e2e6afeb1d5cc0e4744820144541401025b5abeb1d5cc0242a543717454140b5e1b034f01d5cc03062444717454140
  bbox:
  - -112.4680059
  - 34.5394842
  - -112.4675092
  - 34.5398017
publishable: true
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87002494 — Kenwill Apartments

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1904-05 Kenwill Apartments: 2-story 5-unit rowhouse, Mission Eclectic angular parapet punctuated by six false chimneys, stucco over brick (1937), asymmetrical arched windows/doors repeated per unit, individual Craftsman fishscale-shingle porch roof over each entrance, rear 1-story flat-roof extensions, band course below coping. Photo p.1 viewed.

## Match decision

Chosen GERS `69bde92c-654a-4ce6-b62a-e4ccd8ad348b` v2, score 90.0, dist 0.0 m,
area 943.5 m², sources OpenStreetMap, Microsoft ML Buildings. score 90 point-in-footprint, 944m2 complex outline incl rear extensions/courtyards; modelled as two stepped front blocks + rear extensions inside outline.
Margin vs next listed candidate score: 73.8. Anchor = footprint ring
vertex-mean (-112.46777026363635, 34.539657299999995), never the NRHP point [-112.46761721899998, 34.53972031500007].
Identity flag: awaiting judge; footprint complex/merged, unit rhythm placed on modelled north walls only.

## Model / stages / palette / heights

1. Massing: footprint-rooted sub-block(s) on footprint axes (u at 0°),
   roof form per nomination; cross-gable/porch volumes kept as separate
   intersecting/attached volumes where documented, not collapsed to bbox.
2. Openings/features: bay rhythm, doors and windows on modelled walls only.
3. Refinement: parapets/bands, porches attached and legible, chimneys/dormers
   only where evidenced, signage band where documented (lettering not modelled).

Heights eave 7.0 m / total 8.4 m from nomination
stories/dimensions and photo proportion. Palette wall [0.9, 0.84, 0.72, 1], roof
[0.32, 0.3, 0.28, 1], accent [0.3, 0.22, 0.16, 1], texture stucco — from documented
materials, not generic tan. Gaps/inference flagged in held_reason and match
decision; unseen elevations follow documented rhythm. Mapillary not used —
NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 87002494

Scores: 3.5/4/4/4/3 = 3.70
Verdict: PASS
Largest discrepancy: 944 m2 complex footprint gives very deep stepped blocks and blank rear extensions, squashing the 2-storey rowhouse proportion
footprintProblem: complex

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Judge did not sculpt this building. Evidence: nomination Text Section 7 / README evidence summary and Photos PDF page image from cache-az5-3, compared with a fresh render of candidate.gltf (pipeline/render_gltf_png.py) and the sculpt geometry/opening placement. Front elevations on the far side of the isometric render were verified from geometry, not penalised for viewpoint.

Critique: Five-unit rhythm is present on modelled north walls: door + arched window below, paired arched windows above, individual gabled porch roofs, angular Mission parapet steps, six false chimneys and band course. Stucco cream palette matches. Front detail is on the far side of the isometric render but verified in sculpt geometry.

Regression/detail check: False chimneys are correctly false chimneys (not dormers/spires), openings repeat per unit without irregular overlap. Rear extensions are plain rather than over-detailed.
