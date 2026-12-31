---
nrhp_ref: '83002374'
name: Johnson, Louis, Water Tank House
state: idaho
county: lincoln
city: Richfield
address: W of Richfield
gers_id: 841b325b-882a-484b-b524-7b5302c2808c
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.2448096
lat: 43.0248628
eave_height_m: 6.0
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002374.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002374.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002374
sculpt: sculpt.py
anchor:
  lon: -114.2448096
  lat: 43.0248628
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000506b3fbea98f5cc0294f6a792f8345402511d033ac8f5cc0771ac4622f8345404974852dac8f5cc0e89326ef2d83454074cef4b7a98f5cc09bc8cc052e834540506b3fbea98f5cc0294f6a792f834540
  bbox:
  - -114.2448854
  - 43.0248393
  - -114.2447338
  - 43.0248863
footprint_problem: wrong-shape
publishable: false
quality:
  verdict: HELD
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.5
  - 4.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002374 — Johnson, Louis, Water Tank House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate). No stage-4 (judge gate
has not run).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Round water tank house approx 27 ft tall to peak of conical shingled roof, about 18 ft diameter, coursed-rubble dark walls, wooden door at outside of wall with large rectangular stone lintel, no chamber window. Photo from northwest viewed.

## Match decision

Nearest 10.4 m assumptive, but footprint 12.2x4.9 m elongated vs documented round 5.5 m diameter - wrong-shape; modelled round tank via s.cyl centred in footprint. Other candidates larger/rectangular farm buildings rejected. Chosen GERS `841b325b-882a-484b-b524-7b5302c2808c` v4, score 29.6, dist 10.4 m, area 59.9 m2, Overture release 2026-12-16.0. Anchor = footprint ring vertex-mean (-114.244809600, 43.024862800), never the NRHP point (-114.24460730499999, 43.02487680000007).
footprintProblem: wrong-shape

## Model / stages / palette / heights

1. Massing: footprint-rooted frame u at 1.4 degrees, 12.2x4.9 m
   footprint envelope, roof/massing per nomination (see sculpt.py `massing`).
2. Openings/features: plain sash/shop/door/arch openings with documented
   counts, no X/star muntins (see `openings`).
3. Refinement: bands, piers/columns, chimneys, steps, dormers as documented
   (see `refinement`); lettering/signage not modelled.

Total 8.2 m documented (27 ft); cone base 6.0 m from photo.
Wall [0.17, 0.15, 0.14, 1], roof [0.34, 0.3, 0.26, 1], accent [0.08, 0.11, 0.14, 1], texture stone;
wall baseColorFactor set so colour reads without beige texture.
Gaps: Elongated footprint may include adjacent structure; door orientation south assumed. Mapillary not used.

## Judge reviews

# Judge — 83002374 Johnson, Louis, Water Tank House (stage-3, independent)

Method: rendered `rounds/stage-3.gltf` in 4 rotations (0/90/180/270, depth-buffered), compared with nomination Section 7 text and Photos sheet in cache-tranche2-14, and README match record. No sculpt.py/README edited.

Assessment: Best model in set: round coursed-rubble cylinder, conical roof, ~27 ft total height, single wooden door with stone lintel, no chamber window — all match text/photo. Minor: roof too dark vs light shingles in photo, cream eave ring/lintel over-bright, door orientation assumed. Footprint wrong-shape caps footprint <3, so cannot pass despite mean.

Fix instructions: 1. Verify/rematch footprint — elongated outline may include adjacent structure; centre/anchor must be proven. 2. Lighten conical shingle roof, tone eave/lintel to stone. 3. Confirm door azimuth from photo/site before fixing orientation.

Scores: 4.5/4/3.5/3.5/2.5 = 3.60
Verdict: HELD
Largest discrepancy: Round tank sits in an elongated 12.2x4.9 m footprint vs documented ~18 ft diameter — footprint identity/shape unproven.
footprintProblem: wrong-shape
