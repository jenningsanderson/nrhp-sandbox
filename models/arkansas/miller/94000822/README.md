---
nrhp_ref: '94000822'
name: Neif, Charles J., House
state: arkansas
county: miller
city: Texarkana
address: 1410 Pecan St.
gers_id: 840357fa-d794-48f0-9772-2438d71a0a03
overture_version: 5
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity held: see README match decision'
lon: -94.03702925
lat: 33.43685698
eave_height_m: 3.7
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000822.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000822.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000822
sculpt: sculpt.py
anchor:
  lon: -94.03702925
  lat: 33.43685698
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000040ceead3608257c09ed96443edb74040b74604e3608257c00b6eb598e9b74040ca784abd5d8257c0e2c0f572e9b740400c3ac6ba5d8257c0d66e6017eab74040fab7cb7e5d8257c0edb02e13eab74040771ecb715d8257c0212e4a1aedb7404040ceead3608257c09ed96443edb74040
  bbox:
  - -94.0371635
  - 33.4368118
  - -94.0369534
  - 33.4369282
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality
    noted, iteration continues; identity held: see README match decision'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94000822 — Neif, Charles J., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photo sheets in Text PDF viewed; Photos PDF placeholder)

by-1914 one-and-half-story Craftsman bungalow, square/rectangular plan, hipped composition roof exposed rafters, four hipped dormers (front 1 window, others 2), novelty siding, stuccoed brick foundation, recessed wraparound porch front+south on eight box columns, entry with transom + three 1/1 windows front, paired 1/1 north, enclosed glass sleeping porch east/rear + sun room south. Section 7 read; photo viewed.

## Match decision

Chosen GERS `840357fa-d794-48f0-9772-2438d71a0a03` v5, score 32.2, dist 7.8 m,
area 234.4 m², sources Esri Community Maps, Microsoft ML Buildings.
score 32.2 dist 7.8m area 234.4m2 TIED with 103.5m2 house south (same score/dist); chosen larger north footprint (square plan+porch, height 5.2m fits 1.5-story; south too small, height 7.1m). Identity_held tie - judge/coordinator verify.
Anchor = footprint ring vertex-mean (-94.03702925, 33.43685698), never the NRHP point
(-94.03701055599998, 33.43674211200005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.9×19.6 m extents on footprint axes
   (u at 90°, front at +v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 3.7 m / total 6.9 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary checked where identity was ambiguous (no panoramas within
150 m) or not needed where NPS text/photos were sufficient.

## Judge reviews

# Judge — 94000822 (Miller County, Arkansas)

Independent judge (not sculptor). Evidence: nomination Section 7 in cache-miller-a/b (Photos PDF is placeholder PNG; photo sheets in Text PDF where digitized; 100009342/100011830 nomination not digitized), README match/evidence, render of candidate.gltf via pipeline/render_gltf_png.py. Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: recessed wraparound porch on eight box columns and novelty siding do not read clearly
footprintProblem: none

Identity: identity_held tie: larger north 234m2 chosen over 103.5m2 south, same score/dist; verify.
Critique: Hipped roof, four dormers and regular 1/1 openings fit Craftsman bungalow; sleeping porch/sun room weak. Footprint fit capped by tied-candidate identity, not geometry.
Regression/detail check: window regularity and silhouette checked against Section 7 (dormers, chimneys, turret/spire vs finial, signage/inscription, porch columns); defects above are placement/legibility, not added complexity. No sculpt.py edited.
