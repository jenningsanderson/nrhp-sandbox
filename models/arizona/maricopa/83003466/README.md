---
nrhp_ref: '83003466'
name: Dunlap, Charles H., House
state: arizona
county: maricopa
city: Phoenix
address: 650 N. 1st Ave.
gers_id: 1eec30f1-d3a5-4da1-b3a8-5c5b3b69091a
overture_version: 2
status: finished
held_reason: null
lon: -112.07546165
lat: 33.45646631
eave_height_m: 6.8
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003466.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003466.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003466
sculpt: sculpt.py
anchor:
  lon: -112.07546165
  lat: 33.45646631
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000e00000022b2fe85d4045cc003b0a6576fba40406f490ed8d5045cc0976f7d586fba40406f490ed8d5045cc0b73874c46bba40406f490ed8d5045cc0aba45f6c6bba40403434f9c1d4045cc0aba45f6c6bba40403434f9c1d4045cc09995928a6bba4040b2b7393ad3045cc005d6bb896bba404011644ee1d2045cc005d6bb896bba404011644ee1d2045cc0e6e4ea6c6dba40404704e3e0d2045cc086329e526fba40402e8eca4dd4045cc01af274536fba40402e8eca4dd4045cc0c73bd1bf6eba404022b2fe85d4045cc0c73bd1bf6eba404022b2fe85d4045cc003b0a6576fba4040
  bbox:
  - -112.075552
  - 33.4564033
  - -112.075371
  - 33.456523
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83003466 — Dunlap, Charles H., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Inventory form in Photos PDF Section 7 + inset photo viewed toward W (Text not digitized; form text says 650 N 5th Ave, props 1st Ave). Stucco two-story Mission Revival reinforced concrete, main hipped Spanish-tile roof with hipped tile cupola, two tall battered chimneys, porch two street facades corner lot, porte-cochere interior side yard to two-story garage (not modelled), porch arcade flat roof stepped/curvilinear parapet infilled stucco panels large double-hung, front arcade five identical bays one porte-cochere, solid railing curvilinear top, dark projecting bands, short square columns, porch roof deck.

## Match decision

Chosen GERS `1eec30f1-d3a5-4da1-b3a8-5c5b3b69091a` v2, score 39.6, dist 25.4 m,
area 215.0 m², sources OpenStreetMap, USGS Lidar.
Named candidate Dunlap (Charles H.) House score39.6 name-sim1.00 dist25.4 area215; margin over next 20.8.
Anchor = footprint ring vertex-mean (-112.07546165, 33.45646631), never the NRHP point
(-112.07509917699997, 33.45654437200005).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled bounds u -8.8..8.8,
   v -7.4..6.7 m, u at 0°, roof/massing per nomination.
2. Openings/features: panelized (<=1.6 m) flat dark openings with proud trim
   backing on modelled walls only, denser regular rhythm incl. secondary
   elevations, doors/porches/bays as documented.
3. Refinement: bands/cornices/parapets, chimneys seated within total height,
   dormers/balconies/columns seated, signs lettering not modelled.

Palette WALL [0.88, 0.82, 0.7, 1] / ROOF [0.58, 0.3, 0.2, 1] / ACCENT dark glass [0.18, 0.2, 0.22, 1], TEXTURE stucco,
from documented materials above. Heights eave 6.8 m / total 10.6 m:
Eave 6.8/total 10.6m two-story + hip/cupola; Overture h9.7 corroborates, cupola top = total. Gaps/inference flagged in held_reason and match decision; unseen
elevations follow documented rhythm. Mapillary not used — NPS text/photos
(or cited substitute where flagged) were sufficient for massing/openings.

## Judge reviews

# Judge review — 83003466 Dunlap, Charles H., House

Independent judge (did not sculpt), Arizona tranche az8-6 (Maricopa). Evidence: cache-az8-6 Section 7 text + photos where digitized; README identity flags govern footprint caps (assumptive/reassigned/merged/thin-margin/complex/inferred capped below pass). Front and opposite renders of candidate.gltf compared with evidence and sculpt.py palette; renderer ignores wall texture, so materials judged from palette/texture choice in sculpt.py, openings checked visible in renders.

Scores: 4/3.5/4/3.5/3.5 = 3.70
Verdict: PASS
Largest discrepancy: hipped tile cupola is undersized and flat-topped in render, and the porte-cochere / two-story garage are omitted; form-vs-props avenue discrepancy (5th Ave vs 1st Ave) remains flagged
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Named candidate (score 39.6, name-sim 1.00, margin 20.8) with two-story stucco mass, hipped Spanish-tile roof, two tall chimneys, east+south porch arcades with five front bays, infilled panels, dark projecting bands, stepped/curvilinear parapet steps and porch-roof rail. Address discrepancy caps footprint at 3.5 rather than higher, but identity is not held.

## Regression / detail check
Regression/detail: arcade bay rhythm regular, chimneys/cupola seated within total height, rail seated; cupola silhouette is the main detail shortfall, no statue/spire issue.
