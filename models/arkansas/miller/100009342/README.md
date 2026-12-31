---
nrhp_ref: '100009342'
name: Williams-Arnold-Staley House
state: arkansas
county: miller
city: Texarcana
address: 1005 Pecan St.
gers_id: 6bdbf770-0435-41c0-b1dc-7b70734710a0
overture_version: 5
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -94.03768234
lat: 33.43300511
eave_height_m: 7.0
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100009342.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100009342.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100009342
sculpt: sculpt.py
anchor:
  lon: -94.03768234
  lat: 33.43300511
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000002acf17d6688257c0882aa1606bb7404089ee59d7688257c0cfc2f92f6bb7404060a3f66c678257c01d8e53196bb7404078cebb56678257c03eb4eace6eb740402f89b3226a8257c0f71b92ff6eb740402368cc246a8257c03881e9b46eb74040b8c8e2a36a8257c009fd4cbd6eb7404064e190b26a8257c03440b3356cb740402351c3126a8257c010c6f4296cb74040827005146a8257c046216ef36bb7404006df8f36698257c03ae97de36bb7404059ddea39698257c0c3e62d686bb740402acf17d6688257c0882aa1606bb74040
  bbox:
  - -94.0377623
  - 33.4329559
  - -94.0375573
  - 33.4330749
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 2.0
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

# 100009342 — Williams-Arnold-Staley House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1898 Colonial Renaissance (Colonial Revival) house, 4-bed, original fireplaces, soaring ceilings, inviting porches (Airbnb listing summary). NPS nomination Text/Photos not digitized (placeholder PNG returned); Mapillary panoramas none within 150m. Facade detail, siding color and roof form inferred from style+footprint+height and flagged - evidence thin.
Photos PDF returned a placeholder PNG for this tranche; photo sheets are
embedded in the Text PDF where digitized. Mapillary panoramas: none found
within 150 m for the ambiguous/recent refs checked (06001313, 08000726,
08000727, 08000728, 100009342, 100011830); not used.

## Match decision

Chosen GERS `6bdbf770-0435-41c0-b1dc-7b70734710a0` v5, score 90.0, dist 0.0 m,
area 208.3 m², sources Esri Community Maps, Microsoft ML Buildings, name None.
score 90.0 point-in-footprint area 208m2 margin 63 over 55m2 carriage/garage candidate; cardinal 13.1x19.0m, Overture height 7.0m.
Anchor = footprint ring vertex-mean (-94.03768234, 33.43300511), never the NRHP point
(-94.03767402899996, 33.433015064000074).

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.1×19.0 m block on footprint axes
   (u at -90°, front at +v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as
   documented; lettering not modelled.

Heights eave 7.0 m / total 10.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm.

## Judge reviews

# Judge — 100009342 (Miller County, Arkansas)

Independent judge (not sculptor). Evidence: nomination Section 7 in cache-miller-a/b (Photos PDF is placeholder PNG; photo sheets in Text PDF where digitized; 100009342/100011830 nomination not digitized), README match/evidence, render of candidate.gltf via pipeline/render_gltf_png.py. Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 3/3/2/2/4 = 2.80
Verdict: HELD
Largest discrepancy: facade/roof/material are inferred, nomination not digitized, so Colonial Revival identity cannot be verified
footprintProblem: none

Identity: high footprint: point-in, score 90, margin 63; evidence thin.
Critique: Hip roof, porch, chimneys and regular windows are plausible but generic; porches/fireplaces/soaring ceilings from listing summary do not establish openings or color. Evidence-thin cap applies.
Regression/detail check: window regularity and silhouette checked against Section 7 (dormers, chimneys, turret/spire vs finial, signage/inscription, porch columns); defects above are placement/legibility, not added complexity. No sculpt.py edited.
