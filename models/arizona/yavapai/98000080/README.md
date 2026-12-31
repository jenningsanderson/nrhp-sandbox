---
nrhp_ref: '98000080'
name: Cottage Hotel
state: arizona
county: yavapai
city: Seligman
address: Jct. of First St. and Shoeny Ave.
gers_id: 535e10f0-71d3-4a5d-9626-2bb690d005d7
overture_version: 2
status: finished
held_reason: null
lon: -112.87697779999999
lat: 35.327699175
eave_height_m: 3.4
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000080.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000080.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000080
sculpt: sculpt.py
anchor:
  lon: -112.87697779999999
  lat: 35.327699175
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003dc626431f385cc08f6fef1af4a94140849d62d520385cc09b5f28bbf4a941407862d68b21385cc0567d53fdefa94140318b9af91f385cc0b5cd435cefa941403dc626431f385cc08f6fef1af4a94140
  bbox:
  - -112.8770475
  - 35.3276172
  - -112.8769081
  - 35.3277811
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 4.0
  - 4.5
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

# 98000080 — Cottage Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

c1920 Cottage Hotel: 1-story woodframe clapboard (German siding), rectangular plan, compound front-gabled corrugated-tin roof (inverse-gambrel section), full-width front porch with flat parapet and historic 'Cottage Hotel' signage, shed porch roof on four ponderosa posts, picket balustrade, 2/2 and 1/1 sash. Photo p.1 viewed: sign parapet over porch.

## Match decision

Chosen GERS `535e10f0-71d3-4a5d-9626-2bb690d005d7` v2, score 90.0, dist 0.0 m,
area 147.7 m², sources OpenStreetMap, Microsoft ML Buildings. score 90 point-in-footprint, 148m2 (16.5x9.0m); main block + porch split inside footprint depth.
Margin vs next listed candidate score: 70.0. Anchor = footprint ring
vertex-mean (-112.87697779999999, 35.327699175), never the NRHP point [-112.87699207199995, 35.32769432500004].
Identity flag: awaiting judge.

## Model / stages / palette / heights

1. Massing: footprint-rooted sub-block(s) on footprint axes (u at 76°),
   roof form per nomination; cross-gable/porch volumes kept as separate
   intersecting/attached volumes where documented, not collapsed to bbox.
2. Openings/features: bay rhythm, doors and windows on modelled walls only.
3. Refinement: parapets/bands, porches attached and legible, chimneys/dormers
   only where evidenced, signage band where documented (lettering not modelled).

Heights eave 3.4 m / total 5.4 m from nomination
stories/dimensions and photo proportion. Palette wall [0.94, 0.92, 0.88, 1], roof
[0.58, 0.6, 0.62, 1], accent [0.28, 0.24, 0.2, 1], texture clapboard — from documented
materials, not generic tan. Gaps/inference flagged in held_reason and match
decision; unseen elevations follow documented rhythm. Mapillary not used —
NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 98000080

Scores: 3.5/4/4/4.5/4 = 4.00
Verdict: PASS
Largest discrepancy: compound front-gabled/inverse-gambrel corrugated-tin roof is simplified to a plain side-ridge gable behind the sign parapet
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Judge did not sculpt this building. Evidence: nomination Text Section 7 / README evidence summary and Photos PDF page image from cache-az5-3, compared with a fresh render of candidate.gltf (pipeline/render_gltf_png.py) and the sculpt geometry/opening placement. Front elevations on the far side of the isometric render were verified from geometry, not penalised for viewpoint.

Critique: Full-width front porch on four posts, picket-type railings, flat sign parapet with accent sign band, central door and regular sash openings match photo well; white clapboard and tin-grey roof palette correct. Sign lettering not modelled, as acceptable.

Regression/detail check: Porch/sign silhouette is correct (sign band, not a dormer/finial); windows regular, no chimney invented. Roof simplification is the main detail loss.
