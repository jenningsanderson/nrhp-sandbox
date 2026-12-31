---
nrhp_ref: 08000252
name: Davie, William, House
state: idaho
county: power
city: American Falls
address: 703 Hutchinson Ave.
gers_id: fcf96ada-fdf5-4f35-98a2-94ed63a7c869
overture_version: 4
status: finished
held_reason: null
lon: -112.85470275
lat: 42.78122425
eave_height_m: 4.2
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000252.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000252.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000252
sculpt: sculpt.py
anchor:
  lon: -112.85470275
  lat: 42.78122425
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009294f430b4365cc0a0c37c79016445408ca37213b5365cc03c66a032fe6345400a1346b3b2365cc00e164ed2fc634540f8c1f9d4b1365cc041ef8d21006445409294f430b4365cc0a0c37c7901644540
  bbox:
  - -112.854802
  - 42.781153
  - -112.854604
  - 42.781295
publishable: true
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: none
---

# 08000252 — Davie, William, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no photo image in digitized nomination. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos viewed where digitized)

33x43ft 1.5-story Craftsman bungalow brick veneer American bond, full-width inset front porch NW brick closed rails 4 square pillars on brick plinth, side-gable interlocking tile roof exposed rafters rakish verge boards, large shingled gable dormer front pair windows, small shed dormer rear, central brick chimney, cottage window NE/SW ends, rear shed porch. Photos PDF not digitized, no photo image viewed.

## Match decision

Corrected rematch score39.0 dist1.0m area151.2m2 12.0x12.7m vs nomination 10.1x13.1m close; second candidate 9.2m rejected by distance/size. Original candidates ~112m east rejected (matcher bug).
Chosen GERS `fcf96ada-fdf5-4f35-98a2-94ed63a7c869` v4, corrected score 39.0, dist 1.0 m,
area 151.2 m², sources Microsoft ML Buildings, Overture 2026-12-16.0.
Matcher-bug note: supplied `idaho-matches.json` distances/scores are wrong — its
`shapely.affinity.scale(..., origin=pt)` maps the NRHP point to itself, not (0,0),
so scoring was centred ~112 m east of each point and true footprints scored as
~112 m away. Candidates were re-matched correctly from the cached Overture
2026-12-16.0 footprints (`cache-tranche1-2/rematch.json`); east-shifted original
candidates were rejected with that evidence.
Anchor = footprint ring vertex-mean (-112.854702750, 42.781224250), never the NRHP point
(-112.85464519399994, 42.78114989100004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.0×12.7 m frame at 69°, roof/tower
   massing per nomination (see sculpt.py stage-1 block in rounds).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 4.2 m / total 7.4 m from nomination form, stories and
photo proportion (Overture height None). Palette/texture `brick` per
nomination materials. Gaps/inference are flagged in held_reason and match decision
above; unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient or, where not digitized, the detailed Section 7 text was used.

## Judge reviews

# Judge review — 08000252 Davie, William, House

Independent critical judge (did not sculpt this model). Rendered candidate.gltf
(single isometric + four-azimuth views) and compared against nomination
Section 7 text and digitized photos in the tranche1-2 evidence cache;
rematch.json true distances/areas used for footprint fit. Regression/detail
pass: identity, window regularity/bay rhythm, and silhouette details
(spires/crosses, chimneys, dormers, signage) checked against NPS evidence.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 4/3/3/4/4 = 3.6
Verdict: PASS
Largest discrepancy: Front porch pillars/rails and cottage-window detail are simplified; no digitized photo to verify bay rhythm
footprintProblem: none

Rematch dist 1.0 m score 39, area 151.2 m2 close to 33x43 ft (132 m2) plus porch. Side-gable tile-brown roof, large shingled front dormer with pair, small rear shed dormer, central chimney, brick texture and inset porch match Section 7. Openings regular; rear shed porch boxy.
