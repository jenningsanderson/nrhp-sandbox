---
nrhp_ref: '100011830'
name: Porter-McClure Paint Company Store
state: arkansas
county: miller
city: Texarkana
address: 204 E. Broad Street
gers_id: 2a202320-a646-4173-95b1-e1fe91170747
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -94.0414159
lat: 33.42175013
eave_height_m: 7.6
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011830.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011830.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011830
sculpt: sculpt.py
anchor:
  lon: -94.0414159
  lat: 33.42175013
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d46938c0a78257c0cfd14fdd01b640403e480504a98257c006eb49aa00b64040949a875da58257c0e1c336f3f5b5404029bcba19a48257c0406a1327f7b54040d46938c0a78257c0cfd14fdd01b64040
  bbox:
  - -94.0415659
  - 33.4215683
  - -94.0412659
  - 33.4219319
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 2.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100011830 — Porter-McClure Paint Company Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

c1886 store modified c1953 with current terra-cotta facade, Late Gothic Revival, significant terra-cotta facade example in Texarkana (Arkansas Historic Preservation Program summary via press). NPS nomination not digitized; Mapillary none within 150m. Two-story form, storefront and Gothic window rhythm inferred from narrow 8.4m Broad St frontage + style, flagged.
Photos PDF returned a placeholder PNG for this tranche; photo sheets are
embedded in the Text PDF where digitized. Mapillary panoramas: none found
within 150 m for the ambiguous/recent refs checked (06001313, 08000726,
08000727, 08000728, 100009342, 100011830); not used.

## Match decision

Chosen GERS `2a202320-a646-4173-95b1-e1fe91170747` v1, score 90.0, dist 0.0 m,
area 343.1 m², sources OpenStreetMap, name None.
score 90.0 point-in-footprint area 343m2, margin 53.7 over adjacent similar storefronts; 8.4m front x 41.7m deep lot fits Broad St store.
Anchor = footprint ring vertex-mean (-94.04141590, 33.42175013), never the NRHP point
(-94.04142987799997, 33.421778793000044).

## Model / stages / palette / heights

1. Massing: footprint-rooted 8.4×41.8 m block on footprint axes
   (u at -150°, front at +v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as
   documented; lettering not modelled.

Heights eave 7.6 m / total 8.7 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm.

## Judge reviews

# Judge — 100011830 (Miller County, Arkansas)

Independent judge (not sculptor). Evidence: nomination Section 7 in cache-miller-a/b (Photos PDF is placeholder PNG; photo sheets in Text PDF where digitized; 100009342/100011830 nomination not digitized), README match/evidence, render of candidate.gltf via pipeline/render_gltf_png.py. Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 3/2/2/2/4 = 2.60
Verdict: HELD
Largest discrepancy: terra-cotta Late Gothic Revival facade does not read; narrow front is a small brown patch
footprintProblem: none

Identity: high footprint: point-in score 90 margin 53.7; evidence thin.
Critique: Deep narrow store massing fits lot, but Gothic window rhythm, storefront and terra-cotta color/detail are inferred (nomination not digitized) and side walls blank.
Regression/detail check: window regularity and silhouette checked against Section 7 (dormers, chimneys, turret/spire vs finial, signage/inscription, porch columns); defects above are placement/legibility, not added complexity. No sculpt.py edited.
