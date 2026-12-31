---
nrhp_ref: '95000093'
name: Merestone
state: delaware
county: new_castle
city: Newark
address: 1610--1620 Yeatman's Mill Rd., Mill Creek Hundred
gers_id: 2df38b70-1b5c-44c8-a17b-067aec413f1b
overture_version: 2
status: finished
lon: -75.74881145555555
lat: 39.76276367777778
eave_height_m: 6.1
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000093.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000093.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000093
anchor:
  lon: -75.74881145555555
  lat: 39.76276367777778
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000221add41ecef52c00b02d0cda3e14340089bf001f0ef52c09b1e1494a2e143405c0f1599efef52c00899bf9d9fe14340b14a8ee0ebef52c096c338c9a0e143407bc102f3ebef52c0a7b8605fa1e143406a5c493ceaef52c0607c2cd8a1e1434070bd5c7aeaef52c0c4b12e6ea3e143408710fc14ecef52c03c72ffeca2e14340221add41ecef52c00b02d0cda3e14340
  bbox:
  - -75.7490239
  - 39.7626836
  - -75.7486716
  - 39.7628114
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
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

# 95000093 — Merestone

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

NPS Text Section 7 + Photos viewed (north/west, east/service wing, south elevations). Quoted: "four distinct connected sections"; stone wing "one bay, double pile, two story"; log section "three bay, two story log house measuring about 24 feet wide by 20 feet deep"; frame addition "about 19 feet by 18 feet"; service wing "one story with attic, two bay wing" of native stone with "cupola containing a cast iron farm bell"; "Three massive stone chimneys"; north porch "five segmental arches"; bank house, three storeys facing south. Guest house/garage, milk house, stone shed, machinery shed NOT modelled. MATCH: top candidate, exact name, score 58.5.

Identity confidence: confident. Chosen GERS 2df38b70-1b5c-44c8-a17b-067aec413f1b v2,
score 58.5, dist 6.5 m, area 257.1 m2,
Overture height 4.855934143066406, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name "Merestone",
evidence ['dist 6.5m', "name-sim 1.00 'Merestone'"]. NRHP point [-75.74868969699997, 39.76268984600006] (never the anchor).
Anchor = footprint ring vertex-mean (-75.74881145555555, 39.76276367777778), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: stone/log/frame sections west-to-east with separate roof levels + 1-storey stone service wing east, north arched porch and raised south porch, in uv frame at +10 degrees.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture, trim bands, chimneys/dormers/
   porches as documented.

Heights: eave 6.1 m, total 10.0 m (see sculpt.py SPEC note).
Uncertainties: section splits within the merged footprint are proportioned from documented widths (24ft log, 19ft frame); log south wall vs clapboard north cannot both show in one wall material (trim used for log/frame, stone texture overall); basement/bank grade modelled flat; anchor unverified.

## Judge reviews

# Judge NJ34 (independent, did not sculpt) — 95000093 Merestone

Final scores: 3.5/4.0/3.5/3.5/4.0 = 3.7
Verdict: PASS
Largest discrepancy: North porch has six segmental arches spanning the log+frame sections, whereas Section 7 documents five arches, and the service-wing cupola is centred on the ridge rather than near the east gable as in Photo 03.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.

Justification: Massing captures the four connected sections west-to-east — double-pile stone section, log section, frame section, and low one-storey stone service wing — with separate, stepping roof levels and both porches, matching Photos 01/03/05; deductions for section proportions (frame section modelled 7.7 m wide vs documented about 19 ft/5.8 m, log 7.2 m vs about 24 ft correctly) and for the flat grade, which leaves the bank-house south basement as an open under-porch rather than exposed basement walls with doors. Openings closely follow Section 7: one-bay stone north/south, two-bay gable end with attic pair flanking the chimney and basement windows, log door-plus-window north and door between windows south, two-bay frame fronts, and two-bay service wing; regularity/bay rhythm is clean with no regression. Features include the three massive stone chimneys, arched north porch, raised railed south porch, and cupola with bell, but the arch count/span and cupola position are off (above) and the south porch stair in Photo 05 is missing. Materials scored from sculpt.py, not the flat render: WALL [0.48,0.44,0.40] with stone texture for the native-stone sections/chimneys, trim [0.88,0.83,0.72] for the wide beaded clapboard, and roof [0.42,0.38,0.34] for wood shingles are all apt; the exposed-log south wall of the log section is not distinguished from clapboard, which caps the score. Footprint fit is strong: modelled sections plus porches fill the 257.1 m2 footprint in the right order and orientation.

Identity confidence: confident — exact Overture name "Merestone", score 58.5, 6.5 m from NRHP point, and the distinctive four-section bank house with arched porch, three stone chimneys and bell cupola matches the nomination photos; outbuildings correctly excluded, anchor unverified as flagged.
