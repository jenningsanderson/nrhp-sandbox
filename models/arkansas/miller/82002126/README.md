---
nrhp_ref: '82002126'
name: Garrison, Augustus M. House
state: arkansas
county: miller
city: Texarkana
address: 600 Pecan St.
gers_id: 069b7c97-68e2-494f-857c-f72b6d612cbe
overture_version: 5
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -94.03652727
lat: 33.42940025
eave_height_m: 7.2
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002126.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002126.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002126
sculpt: sculpt.py
anchor:
  lon: -94.03652727
  lat: 33.42940025
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000005df525c0558257c0999537d1f8b6404087b9eef7558257c021037976f9b64040d481aca7568257c06f168acff8b640403eed4b91578257c0da4246f6f7b64040f70fd88b578257c0a58ba8e4f7b64040503e986f588257c08e356d10f7b6404086cabf96578257c0003f3e7cf4b6404098079f9c578257c0d08c8f60f4b6404021c033eb568257c08337ff0af4b64040a4422be6568257c0c5268d2cf4b64040f2102109568257c04dc2e0f5f4b64040aa4ab615568257c0dcaada24f5b64040043a9336558257c0e1c336f3f5b6404099107349558257c04128942af6b6404075b05989548257c0ed0f94dbf6b640404b2e104e558257c0dae0e93af9b640405df525c0558257c0999537d1f8b64040
  bbox:
  - -94.0366477
  - 33.4293226
  - -94.0364097
  - 33.429488
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002126 — Garrison, Augustus M. House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photo sheets in Text PDF viewed; Photos PDF placeholder)

1895 two-and-half-story Queen Anne wood-frame house, hip roof with cross gables, round two-story SW corner turret with conical shingled roof, chamfered half-hexagon bays, one-story wraparound porch with turned columns on square piers + Eastlake gable, second-floor balcony under front cross gable with bank of three gable windows, imbricated shingles, 1/1 windows with classical surrounds. Section 7 read; photo viewed.

## Match decision

Chosen GERS `069b7c97-68e2-494f-857c-f72b6d612cbe` v5, score 39.2, dist 0.8 m,
area 226.6 m², sources Esri Community Maps, Microsoft ML Buildings.
score 39.2 dist 0.8m area 226.6m2, margin 16.0 over 43m2 outbuilding; identity high (near point, size fits).
Anchor = footprint ring vertex-mean (-94.03652727, 33.42940025), never the NRHP point
(-94.03649225299995, 33.429350656000054).

## Model / stages / palette / heights

1. Massing: footprint-rooted 19.6×13.4 m extents on footprint axes
   (u at 30°, front at +v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 7.2 m / total 10.4 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary checked where identity was ambiguous (no panoramas within
150 m) or not needed where NPS text/photos were sufficient.

## Judge reviews

# Judge — 82002126 (Miller County, Arkansas)

Independent judge (not sculptor). Evidence: nomination Section 7 in cache-miller-a/b (Photos PDF is placeholder PNG; photo sheets in Text PDF where digitized; 100009342/100011830 nomination not digitized), README match/evidence, render of candidate.gltf via pipeline/render_gltf_png.py. Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 3/2/3/3/4 = 3.00
Verdict: HELD
Largest discrepancy: wraparound porch, Eastlake gable, balcony and chamfered bays do not read; side elevation blank
footprintProblem: none

Identity: high: dist 0.8m score 39.2 margin 16.
Critique: Conical turret and cross-gable hip roof are strong silhouette matches; imbricated shingles, turned columns and three-window gable bank absent.
Regression/detail check: window regularity and silhouette checked against Section 7 (dormers, chimneys, turret/spire vs finial, signage/inscription, porch columns); defects above are placement/legibility, not added complexity. No sculpt.py edited.
