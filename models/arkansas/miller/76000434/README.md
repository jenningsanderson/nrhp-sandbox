---
nrhp_ref: '76000434'
name: Orr School
state: arkansas
county: miller
city: Texarkana
address: 831 Laurel St.
gers_id: ee1edfc2-f028-4de7-bc3d-e51e5ebdd7cb
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -94.04221715
lat: 33.43027583
eave_height_m: 4.2
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000434.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000434.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000434
sculpt: sculpt.py
anchor:
  lon: -94.04221715
  lat: 33.43027583
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000002ff4a9db68257c08558a25813b74040bb3e181db58257c05842d2020fb74040464bd4c1b08257c01aea663513b740408d0b0742b28257c0dcbf0d8c17b7404002ff4a9db68257c08558a25813b74040
  bbox:
  - -94.0423959
  - 33.4301456
  - -94.0420384
  - 33.4304061
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76000434 — Orr School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

c1880 Orr School, one-story (second removed 1920, rear additions, hip roof exposed rafters), white shiplap rectangle, facade arched double entry fan transom bracket overhang, centered hip dormer two louvered vents above entry, NW+SE elevations two sets of five 9/9 double-hung windows each plus rear set of five. Section 7 read.
Photos PDF returned a placeholder PNG for this tranche; photo sheets are
embedded in the Text PDF where digitized. Mapillary panoramas: none found
within 150 m for the ambiguous/recent refs checked (06001313, 08000726,
08000727, 08000728, 100009342, 100011830); not used.

## Match decision

Chosen GERS `ee1edfc2-f028-4de7-bc3d-e51e5ebdd7cb` v2, score 90.0, dist 0.0 m,
area 482.0 m², sources OpenStreetMap, Microsoft ML Buildings, name None.
score 90.0 point-in-footprint area 482m2 margin 65.3; 17.0m facade x 28.5m deep on downtown grid axes.
Anchor = footprint ring vertex-mean (-94.04221715, 33.43027583), never the NRHP point
(-94.04220350099996, 33.43020468000003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 17.0×28.6 m block on footprint axes
   (u at 120°, front at +v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as
   documented; lettering not modelled.

Heights eave 4.2 m / total 6.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm.

## Judge reviews

# Judge — 76000434 (Miller County, Arkansas)

Independent judge (not sculptor). Evidence: nomination Section 7 in cache-miller-a/b (Photos PDF is placeholder PNG; photo sheets in Text PDF where digitized; 100009342/100011830 nomination not digitized), README match/evidence, render of candidate.gltf via pipeline/render_gltf_png.py. Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 3/2/2/3/4 = 2.80
Verdict: HELD
Largest discrepancy: sets of five 9/9 windows per elevation and arched double entry with hip dormer do not read
footprintProblem: none

Identity: high: point-in score 90 margin 65.3.
Critique: Low hip-roof shiplap rectangle is right in massing/color, but openings are small and sparse, entry fan/bracket and louvered dormer absent.
Regression/detail check: window regularity and silhouette checked against Section 7 (dormers, chimneys, turret/spire vs finial, signage/inscription, porch columns); defects above are placement/legibility, not added complexity. No sculpt.py edited.
