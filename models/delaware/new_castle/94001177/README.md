---
nrhp_ref: '94001177'
name: Springer--Cranston House
state: delaware
county: new_castle
city: Marshalltown
address: 1015 Stanton Rd., Mill Creek Hundred
gers_id: 1d92fc0c-9f8e-471f-8d0a-88591459f170
overture_version: 2
status: finished
lon: -75.63837578571429
lat: 39.725888
eave_height_m: 6.2
total_height_m: 9.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001177.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001177.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001177
anchor:
  lon: -75.63837578571429
  lat: 39.725888
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000720ba716dbe852c0717bdd7de9dc4340786cba54dbe852c030c099f3e7dc4340f0744243dae852c0d732198ee7dc4340376c5b94d9e852c0584744e7ebdc4340f5e62620dce852c05d8eb2d9ecdc4340a78efa90dce852c01d35cb0aeadc4340720ba716dbe852c0717bdd7de9dc4340
  bbox:
  - -75.6384623
  - 39.7258165
  - -75.63828
  - 39.7259781
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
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

# 94001177 — Springer--Cranston House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

NPS Text Section 7 + Photos viewed (south/west, east, north elevations). Quoted: "four-bay, two-and-a-half story coursed rubble stone dwelling with a two-story stuccoed rubble stone service wing"; "first floor sash follows a six-over-nine light configuration while the second floor is glazed with six-over-six"; "plain post supported shed roof porch runs across the south elevation"; "two gable dormers on the north elevation"; stone is near-black Brandywine granite. MATCH: top candidate chosen, exact Overture name, score 51.2.

Identity confidence: confident. Chosen GERS 1d92fc0c-9f8e-471f-8d0a-88591459f170 v2,
score 51.2, dist 13.8 m, area 166.0 m2,
Overture height 8.636231422424316, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name "Springer-Cranston House",
evidence ['dist 13.8m', "name-sim 1.00 'Springer-Cranston House'"]. NRHP point [-75.63813759199996, 39.72600437700004] (never the anchor).
Anchor = footprint ring vertex-mean (-75.63837578571429, 39.725888), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: stone main block + south porch strip + stucco service wing protruding south, read from footprint hexagon in uv frame at -15 degrees.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture, trim bands, chimneys/dormers/
   porches as documented.

Heights: eave 6.2 m, total 9.9 m (see sculpt.py SPEC note).
Uncertainties: footprint is a simplified hexagon merging main/porch/wing; wing end follows footprint+photos (text says southwest corner, footprint/photo place it at the east end of the south front); main depth includes porch strip; anchor unverified.

## Judge reviews

# Judge NJ34 (independent, did not sculpt) — 94001177 Springer--Cranston House

Final scores: 3.5/4.0/4.0/3.5/3.5 = 3.7
Verdict: PASS
Largest discrepancy: Service wing is a full gable-roofed block at the southeast end, whereas Section 7 describes a flounder/shed-roofed wing against the southwest corner (photos/footprint support the modelled end, so this is a text-vs-evidence conflict, not a clear sculpt error).
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.

Justification: Massing reads correctly against Photos 01/03/05 — 2.5-storey four-bay stone main block with gable roof, lower stuccoed two-storey wing protruding south, and plain-post shed porch across the exposed south front; heights (eave 6.2 m, ridge 9.0 m, chimney 9.9 m) are consistent with the 2.5-storey description and Overture height 8.64 m. Openings follow Section 7: four-bay south front with off-centre door, taller first-floor sash (6/9) than second (6/6), regular four-bay north front, two windows per floor plus attic pair on the gable ends, and a plausible wing fenestration; the north door visible in Photo 05 is omitted and the small central roof light between the dormers is missing, hence not higher. Features are well chosen: two north gable dormers, box cornice band, stuccoed west gable chimney, porch posts and steps, with no irregular/overlapping window regression. Materials scored from sculpt.py, not the flat render: WALL [0.34,0.32,0.30] with stone texture is a credible dark grey-brown for near-black Brandywine granite (could be darker), trim [0.88,0.83,0.72] gives the stuccoed wing/chimney, and roof [0.30,0.29,0.28] suits asphalt. Footprint fit is good in area and placement (main+porch+wing fill the 166 m2 hexagon) but the simplified hexagon merges the three parts, so corners/depths are approximate.

Identity confidence: confident — exact Overture name "Springer-Cranston House", score 51.2, 13.8 m from NRHP point, and the modelled form (dark stone four-bay block, stucco wing, south porch, north dormers) matches the nomination photos; no wrong-building concern, anchor unverified as flagged.
