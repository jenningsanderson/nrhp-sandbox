---
nrhp_ref: 71000049
name: Hunt Memorial Library
state: new-hampshire
county: hillsborough
city: Nashua
address: 6 Main St.
gers_id: cdbb46a1-73da-40a1-b54a-a7156ea2c596
overture_version: 2
status: held
lon: -71.46606358
lat: 42.75571832
eave_height_m: 7.0
total_height_m: 19.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000049.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000049.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000049
sculpt: sculpt.py
anchor:
  lon: -71.46606358
  lat: 42.75571832
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000015000000f1dcd671d7dd51c007019e59b76045406ea296e6d6dd51c04ac851cab56045402fc214e5d2dd51c001c864ccb86045403b9ee0acd2dd51c0f5d72b2cb86045407172bf43d1dd51c0bf901f3bb9604540fa55ca7cd1dd51c01e7fb3deb9604540a19a37f3d0dd51c0364bb846ba60454006bcccb0d1dd51c0f33b4d66bc60454030551ffed0dd51c0f9f884ecbc6045404d20dbe8d2dd51c0207af76cc2604540e1f08288d4dd51c0d915e934c1604540344e9e0dd4dd51c03f856dd5bf604540996f33cbd4dd51c0694cd246bf6045403a257bdfd3dd51c064dd89a3bc604540b715b13ed4dd51c06481655bbc604540ed5921f6d3dd51c0caa8328cbb604540fed87ff8d4dd51c0e80995c9ba604540ce99fe36d5dd51c05330197dbb60454080f3e2c4d7dd51c0a1a58691b96045405caad216d7dd51c01f9f909db7604540f1dcd671d7dd51c007019e59b7604540
  bbox:
  - -71.4662945
  - 42.7555478
  - -71.4658783
  - 42.7559334
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 71000049 — Hunt Memorial Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate, no model).
Status held: judge 3/3/3/4/4 = 3.40 HELD; stage-5 fix applied, awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

1903 Cram Goodhue Ferguson Gothic, red brick Flemish bond + limestone trim, central tower/lantern with clock, north/south/east wings from center, west main entrance, diamond leaded windows, heavy oak doors, 7 roofs. Photos NW view north wing+tower+west entrance and opposite wing/tower view viewed: crenellated square clock tower, tall pointed-arch traceried windows below clock, low hipped-roof wings with narrow slit windows, round stair turret at tower corner.

## Match decision

confident: point-in-footprint score90 dist0, footprint wings+tower plan matches; Overture name is current funeral-home use, rejected as identity label not footprint. Chosen GERS `cdbb46a1-73da-40a1-b54a-a7156ea2c596` v2, score 90.0,
dist 0.0 m, area 629.9 m². Anchor = footprint ring vertex-mean
(-71.466063580, 42.755718320), never the NRHP point [-71.46617995899999, 42.75564086500003].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof/tower forms per nomination (frame u at 27°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, steps, finials/clocks as documented; lettering not modelled.
5. Fix round (stage-5, judge largest discrepancy): Central tower shrunk 11x11 m to 7.5x7.5 m to photo proportion (turret/crenellation/clocks/Gothic tower windows resized with it); limestone eaves bands on all wings + corner quoins; diamond-leaded trim diamonds on west/south/north wing windows; roof-green replaced with slate-grey; two cross-gable roofs added toward documented seven roofs. Window regularity retained.

Heights eave 7.0 m / total 19.5 m from nomination
form/story count and photo proportion (documented tower heights where stated).
Unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Judge review — 71000049 Hunt Memorial Library
Judge agent: 99c0f58b-31e5-4407-a48d-296bf80c8941
Final scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: Shrink the 11x11m central tower to photo proportion and restore limestone trim/diamond-leaded Gothic windows; tower currently dominates the wings.
footprintProblem: none
Confident point-in-footprint; wings-plus-tower plan matches footprint and west entrance orientation is correct.
Crenellated square clock tower, round stair turret, clock discs and tall pointed-arch tower windows are present.
Three simplified hipped roofs replace documented seven roofs; wing slit windows are over-regular and diamond leading is absent.
Red brick is correct but limestone trim is minimal and dark accent/roof-green are not evidenced as shown.
Massing proportions, not identity, keep it below the pass bar.

## Re-judge after stage 5
Re-judge scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: Remove or properly evidence the cross-gable overlays intersecting the hip roofs, and scale diamond trim to fit inside the narrow wing glazing.
footprintProblem: none
Tower shrink to 7.5 m, limestone bands/quoins and slate-grey roof improve proportion and materials vs stage 3.
Offsetting regressions: two unevidenced cross-gables cut through hip roofs, and 1.0 m diamond trim overhangs 0.62 m slit windows onto brick.
Clock discs still crowd the crenellation; seven documented roofs remain unmodelled. No net improvement vs prior 3.40.
