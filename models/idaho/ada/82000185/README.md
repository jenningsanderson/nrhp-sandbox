---
nrhp_ref: '82000185'
name: C. C. Cavanah House
state: idaho
county: ada
city: Boise
address: 107 E. Idaho St.
gers_id: da6210bb-0860-4182-b8fd-7e6fdd512bdb
overture_version: 2
status: finished
held_reason: null
lon: -116.19428856666667
lat: 43.61178953333334
eave_height_m: 6.8
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000185.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000185.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000185
sculpt: sculpt.py
anchor:
  lon: -116.19428856666667
  lat: 43.61178953333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000275eaffa6d0c5dc09b81db2450ce45405c3d27bd6f0c5dc000e5efde51ce45400795b88e710c5dc0e49535fb4dce454050ee2d9b6f0c5dc01bc9d4134cce4540a409ca236e0c5dc0fb75a73b4fce4540689258526e0c5dc060dff3684fce4540275eaffa6d0c5dc09b81db2450ce4540
  bbox:
  - -116.194431
  - 43.6116967
  - -116.1942126
  - 43.6118735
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

# 82000185 — C. C. Cavanah House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"two-story frame colonial house, generally cubical body, low-pitched pyramidal roof, outset cross-facade entry porch with broadly hipped roof on squared columns, entrance left-of-center, clapboard first story and square shingles second and on hipped attic dormer at center front, chimney outset from east side wall, beveled dining bay left rear (photo from northeast)"

## Match decision

Point-in footprint 11.8x16.2 m converging with cubical body plus cross-facade porch and rear bay; larger neighbouring outlines rejected.
Chosen GERS da6210bb-0860-4182-b8fd-7e6fdd512bdb v2 score 90.0 dist 0.0 m
area 179.7 m2 (Overture 2026-12-16.0, idaho-matches.json).
Anchor = footprint ring vertex-mean (-116.19428856666667, 43.61178953333334), never the NRHP point
(-116.19423172899997, 43.61179571800005).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination; documented size
   inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat
   sash, dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers as
   documented; lettering not modelled.

Heights eave 6.8 m / total 9.0 m from documented dimensions
where given and photo proportion. Wall [0.8, 0.76, 0.68, 1], roof [0.42, 0.36, 0.3, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor
left white/absent so the texture carries the colour.
Gaps: Rear bay and small rear porch positions from text; upper shingle tone carried by roof material (two-tone split).
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 4/4/3/3/4 = 3.6
Verdict: PASS
Largest discrepancy: upper shingle story is rendered near-black brown and the side chimney is oversized/striped
footprintProblem: none
Cubical two-story body, low pyramidal roof, hipped cross-facade porch on squared columns, centre-front dormer, beveled bay and point-in footprint all match nomination and northeast photo; clapboard/shingle two-tone split is present though exaggerated.
