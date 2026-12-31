---
nrhp_ref: '06001313'
name: Mullins Court
state: arkansas
county: miller
city: Texarkana
address: 605 Hickory St.
gers_id: c1db0a68-e52f-4c80-8cdb-e70ad44ec1e7
overture_version: 5
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity held: see README match decision'
lon: -94.03554495
lat: 33.43116682
eave_height_m: 6.2
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06001313.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06001313.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06001313
sculpt: sculpt.py
anchor:
  lon: -94.03554495
  lat: 33.43116682
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000bee94c90478257c03b3025372fb740407c28d192478257c012cb1c812eb74040d1a86510448257c0d6e07d552eb74040d7ad5406448257c005734fb230b740406ce05861448257c05871aab530b7404007a51e58448257c016342db132b7404088d3eefc478257c0105d50df32b740402fd0a403488257c0dbabea4031b7404088a5dcd8478257c088ad8f3d31b74040b84082e2478257c0fa6ea9392fb74040bee94c90478257c03b3025372fb74040
  bbox:
  - -94.0356454
  - 33.4311015
  - -94.0354019
  - 33.43124
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 2.0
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

# 06001313 — Mullins Court

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1928 two-story 12-unit Colonial Revival U-shaped orange-brick apartment, hip roof diamond composite shingle, wings around raised courtyard with fountain facing Hickory St (NE), 6/1 windows groups of 2-3 (middle 8/1), limestone French-door surrounds + 'Mullins Court' panel, 12 chimneys (4 per leg), north solariums clapboard. Section 7 read; courtyard photo viewed.
Photos PDF returned a placeholder PNG for this tranche; photo sheets are
embedded in the Text PDF where digitized. Mapillary panoramas: none found
within 150 m for the ambiguous/recent refs checked (06001313, 08000726,
08000727, 08000728, 100009342, 100011830); not used.

## Match decision

Chosen GERS `c1db0a68-e52f-4c80-8cdb-e70ad44ec1e7` v5, score 19.6, dist 20.4 m,
area 305.8 m², sources Esri Community Maps, Microsoft ML Buildings, name None.
score 19.6 dist 20.4m area 306m2, nearest candidate, centroid matches published coordinates; Overture outline is solid rectangle (courtyard filled by ML footprint) so U modelled within outer 15.3x22.6m rectangle. Assumptive <=25m, identity_held.
Anchor = footprint ring vertex-mean (-94.03554495, 33.43116682), never the NRHP point
(-94.03576360699998, 33.43139510300006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.3×22.6 m block on footprint axes
   (u at -90°, front at +v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as
   documented; lettering not modelled.

Heights eave 6.2 m / total 8.4 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm.

## Judge reviews

# Judge — 06001313 (Miller County, Arkansas)

Independent judge (not sculptor). Evidence: nomination Section 7 in cache-miller-a/b (Photos PDF is placeholder PNG; photo sheets in Text PDF where digitized; 100009342/100011830 nomination not digitized), README match/evidence, render of candidate.gltf via pipeline/render_gltf_png.py. Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 4/3/3/2/2 = 2.80
Verdict: HELD
Largest discrepancy: orange-brick material renders tan and limestone French-door surrounds/name panel absent
footprintProblem: complex

Identity: identity_held assumptive: nearest, dist 20.4m, score 19.6.
Critique: U plan around courtyard, hip roof, grouped windows and many chimneys read well. Solid ML footprint fills courtyard, so outer rectangle is not the true U footprint; solariums/fountain not legible.
Regression/detail check: window regularity and silhouette checked against Section 7 (dormers, chimneys, turret/spire vs finial, signage/inscription, porch columns); defects above are placement/legibility, not added complexity. No sculpt.py edited.
