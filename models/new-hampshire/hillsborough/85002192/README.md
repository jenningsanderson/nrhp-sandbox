---
nrhp_ref: 85002192
name: St. George's School and Convent
state: new-hampshire
county: hillsborough
city: Manchester
address: 12 Orange St.
gers_id: 176a769e-a405-4320-90ca-ca2fd1cad34e
overture_version: 3
status: finished
held_reason: null
lon: -71.45966901
lat: 42.99711454
eave_height_m: 12.0
total_height_m: 16.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002192.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002192.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002192
sculpt: sculpt.py
anchor:
  lon: -71.45966901
  lat: 42.99711454
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000e89a6e7e68dd51c0be1cd198a47f45409bcf149568dd51c05e280582a57f4540590e999768dd51c0b759619fa57f4540b02d4d5b6ddd51c0b817e2a2a47f454004d083166ddd51c0b37a87dba17f4540392861a66ddd51c05a492bbea17f4540510e0b5a6ddd51c04413cda89e7f454093173ec76cdd51c0320400c79e7f454046d9b6836cdd51c00f20e80d9c7f454042b85dc367dd51c07aa290099d7f4540e89a6e7e68dd51c0be1cd198a47f4540
  bbox:
  - -71.4598175
  - 42.9969499
  - -71.4594582
  - 42.9972419
publishable: true
footprint_problem: complex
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
---

# 85002192 — St. George's School and Convent

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed, text+photos)

Two connected-in-description late-19th-c. Romanesque Revival brick buildings: 1898 three-story square-plan school west end, high slate hipped roof copper cap, square chimneys N/S slopes, brownstone/brick dentil bands, raised basement 3/3, two-stage recessed arched window bays 8/2 first/second, 6/1 third, west facade projecting central bay flanked by arched entrances; 1899 three-story T-plan convent 40ft east, slate hipped roof, gabled dormers paired arched windows, central chimney, granite watertable, dentil band, rusticated first story, segmental-arch second/rectangular third windows, south projecting three-bay pavilion with monumental brownstone portal. Photo 1 (school SW, convent right) viewed.

## Match decision

Chosen both: 176a769e v3 area719.9 school (23.9x29.2m + west bay) and 21956895 v2 area500.8 convent T-plan east. Rejected 7b162fdd north building 17.4m (alley/north houses).
Identity: confident complex: school west footprint 176a769e score31.7 dist8.3 + convent east 21956895 score39.8 dist0.2, 40ft apart per nomination, both contributing; primary GERS = school, convent modelled at +25.6u offset.
Anchor = primary footprint ring vertex-mean (-71.459669010, 42.997114540), never the NRHP point [-71.45938679499994, 42.997146300000054].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof/tower forms per nomination (u at 8.0°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, crosses/clocks as documented; lettering not modelled.

Heights eave 12.0 m / total 16.4 m from nomination form and photo proportion.
Unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 85002192 St. George's School and Convent
Judge agent: 9a88571b-4fcf-400b-b18a-a0aa1f555398
Final scores: 4/3/3/4/4 = 3.6
Verdict: PASS
Largest discrepancy: Open windows on the school's west flanking walls (only the projecting central bay is fenestrated; one entrance is buried behind it).
footprintProblem: complex

Two-building complex correctly modelled on two footprints 40 ft apart: square school with high slate hip and convent T-plan with south pavilion, portal and gabled dormers.
Arched two-stage school bays, dentil bands, raised basement, N/S school chimneys and convent central chimney match text/photo.
West school elevation is largely blank either side of the projecting bay, contrary to the photo, and the convent gets one hip over T-plus-pavilion rather than differentiated roofs.
Convent south front has four windows plus portal, not a clean three-bay pavilion rhythm.
