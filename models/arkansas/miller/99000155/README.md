---
nrhp_ref: '99000155'
name: Wadley, J.K., House
state: arkansas
county: miller
city: Texarkana
address: 618 Pecan St.
gers_id: 82c0f964-53a7-4776-980c-b6a658e94c1d
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity held: see README match decision'
lon: -94.03649747
lat: 33.42980943
eave_height_m: 7.0
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000155.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000155.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000155
sculpt: sculpt.py
anchor:
  lon: -94.03649747
  lat: 33.42980943
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000e6c127e7558257c0bc74931804b74040747973b8568257c026d75e5507b74040aa2d7590578257c0eb6289bd06b74040bc427ae5558257c06b6e3b2300b74040b75acc74548257c011ad702601b74040168e7b4e558257c0273ff38304b74040e6c127e7558257c0bc74931804b74040
  bbox:
  - -94.0365945
  - 33.4296917
  - -94.0364048
  - 33.4299113
publishable: false
footprint_problem: merged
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

# 99000155 — Wadley, J.K., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photo sheets in Text PDF viewed; Photos PDF placeholder)

1895 two-story Free Classic Queen Anne frame house, hipped roof side gables, weatherboard lower + fishscale shingles upper, wraparound porch with pedimented gable + grouped columns on piers + dentil cornice, oversized dormer Palladian louvered vents, large Florentine stained-glass window, onion-dome turret with finial at rounded south corner, porte-cochere + sun room SE, 1904 rear addition, two corbeled brick chimneys. Section 7 read; photo viewed. Guest house/garage not modelled.

## Match decision

Chosen GERS `82c0f964-53a7-4776-980c-b6a658e94c1d` v4, score 31.3, dist 8.7 m,
area 170.7 m², sources Microsoft ML Buildings.
score 31.3 dist 8.7m area 170.7m2 east-of-Pecan candidate chosen over top-scored 289.8m2 west-of-Pecan complex (score 33.0): nomination front SW + SE porte-cochere and Garrison 600 Pecan alignment place house east of Pecan; west candidate faces wrong way. Identity_held close margin; footprint diagonal/merged with porte-cochere flagged.
Anchor = footprint ring vertex-mean (-94.03649747, 33.42980943), never the NRHP point
(-94.03660410399999, 33.42971049100004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 25.3×10.4 m extents on footprint axes
   (u at 120°, front at +v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 7.0 m / total 10.2 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary checked where identity was ambiguous (no panoramas within
150 m) or not needed where NPS text/photos were sufficient.

## Judge reviews

# Judge — 99000155 (Miller County, Arkansas)

Independent judge (not sculptor). Evidence: nomination Section 7 in cache-miller-a/b (Photos PDF is placeholder PNG; photo sheets in Text PDF where digitized; 100009342/100011830 nomination not digitized), README match/evidence, render of candidate.gltf via pipeline/render_gltf_png.py. Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: wraparound porch, Palladian dormer, Florentine stained glass and porte-cochere do not read; footprint diagonal/merged
footprintProblem: merged

Identity: identity_held close margin: east-of-Pecan 170.7m2 chosen over west complex; footprint merged/diagonal.
Critique: Hip roof, side gables, onion-dome turret silhouette and regular windows present; fishscale/weatherboard contrast and grouped porch columns weak, floating elements behind roof.
Regression/detail check: window regularity and silhouette checked against Section 7 (dormers, chimneys, turret/spire vs finial, signage/inscription, porch columns); defects above are placement/legibility, not added complexity. No sculpt.py edited.
