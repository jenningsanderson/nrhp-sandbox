---
nrhp_ref: '83001373'
name: Alfred L. Hudson House
state: delaware
county: kent
city: Kenton
address: DE 90
gers_id: 0c7b9269-f9a3-4912-9b41-99c7af6ecd91
overture_version: 1
status: finished
lon: -75.62225715999999
lat: 39.26828411333334
eave_height_m: 6.4
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001373.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001373.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001373
anchor:
  lon: -75.62225715999999
  lat: 39.26828411333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f00000070dc18f1d3e752c01f9dbaf259a24340d52bc0d2d4e752c0c79fa86c58a24340ac9b4132d3e752c0f26c455156a24340468b7d13d4e752c0161b4ef454a243406a1fe16ad3e752c0887a0b3554a243406aacb310d3e752c0d5fdadae54a24340dc7e9eabd2e752c0f3e8465854a243405f0432e0d1e752c0b62682dd55a24340d0bc772fd2e752c0bcb5a73f56a24340772ff7c9d1e752c0f152a00557a243407715527ed2e752c07a1c06f357a24340ac42b923d2e752c0a353fc8458a243404732f504d3e752c07311df8959a243405ed0e748d3e752c07f91860959a2434070dc18f1d3e752c01f9dbaf259a24340
  bbox:
  - -75.6223647
  - 39.2681948
  - -75.6221795
  - 39.26837
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 4e6d4970-99a8-433b-b68d-cc53d0ad9ec8
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001373 — Alfred L. Hudson House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Text K-1378: 1880s Gothic Revival/Queen Anne, '5-bay, center-hall, 2-story plan with rear wing', cross gables front facade and east side rear wing, 2/2 windows, double 1/1 center second floor and cross gables, brackets heavy cornice, front and rear porches square classical posts, brick foundation full basement, balloon frame weatherboard now aluminum siding. Photos SE/W: front cross gable, screened front porch, east gable side, rear wing cross gable, rear porch/enclosed section, finial.

MATCH: TOP candidate chosen: named 'Alfred L. Hudson House' OSM score46.7 dist143.5m area158.6m2 south toward Road 90, complex outline = main+porch+rear wing; ML rectangles north (27fdc9db/aa7c3408) are farm buildings behind house. Identity high (name+form+road side).
Chosen GERS 0c7b9269-f9a3-4912-9b41-99c7af6ecd91 v1, score 46.7, dist 143.5 m, area 158.6 m2, Overture height None, sources ['OpenStreetMap'], name Alfred L. Hudson House, evidence ['polygon-overlap 1.00 of footprint', "name-sim 0.67 'Alfred L. Hudson House'"]. NRHP point [-75.62292388533331, 39.26957655333341] (never the anchor).
Anchor = footprint ring vertex-mean (-75.62225715999999, 39.26828411333334), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination text and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands, cornices/chimneys/porches/dormers as documented.

Heights: eave 6.4 m, total 10.2 m. Eave 6.4/ridge 9.6m, cross-gable finial 10.2m from Photos; no Overture height.
Unseen elevations follow the documented bay rhythm; inferred splits are labelled in the sculpt.py docstring. Footprint problem: complex outline; main/wing/porch splits inferred from outline notches.

## Judge reviews

# Judge — 83001373 Alfred L. Hudson House (KJ12, separate critical judge, did not sculpt)
Final scores: 3.5/3.5/3.5/4.0/3.5 = 3.6
Verdict: PASS
Largest discrepancy: Screened front porch is reduced to an open post porch over only part of the facade.
footprintProblem: none
Justification: Massing/roof 3.5 — 2-story 5-bay main block, rear wing and front/east cross gables match SE/W photos; cross gables modelled as large dormers. Openings/bays 3.5 — regular 5-bay rhythm, double centre upper windows and cross-gable pairs; some side/rear openings inferred. Features 3.5 — heavy cornice/brackets, finial, chimneys and porch posts/rail present; screening and square-post detail coarse. Materials/color 4.0 — pale weatherboard/clapboard and dark roof match photos. Footprint fit 3.5 — complex named outline fits main+porch+rear wing, splits inferred from notches.
Identity: High — exact-name OSM footprint toward DE 90 with matching cross-gabled form; northern ML rectangles correctly treated as farm buildings, despite 143.5 m NRHP-point offset.
