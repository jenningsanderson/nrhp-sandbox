---
nrhp_ref: 08000869
name: Hailey Masonic Lodge
state: idaho
county: blaine
city: Hailey
address: 100 S. 2nd Ave.
gers_id: 1c066676-9328-4f85-8ca9-bf55963e8289
overture_version: 2
status: held
held_reason: held pending review
lon: -114.313141125
lat: 43.522191325
eave_height_m: 6.6
total_height_m: 7.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000869.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000869.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000869
sculpt: sculpt.py
anchor:
  lon: -114.313141125
  lat: 43.522191325
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c6f6ff1609945cc0fc0bf3d4d9c245409a3a34d10c945cc0a4422be6d6c245404d2d5beb0b945cc07bb5487fd4c24540ae89bb3008945cc0683ee76ed7c24540c6f6ff1609945cc0fc0bf3d4d9c24540
  bbox:
  - -114.3132823
  - 43.5221099
  - -114.3129999
  - 43.5222727
publishable: false
footprint_problem: unsure-match
quality:
  verdict: null
  score: null
  scores_massing_openings_features_materials_footprint: null
  footprint_fit: null
  held_reason: held pending review
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 08000869 — Hailey Masonic Lodge

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1937 one-story red brick Masonic Lodge with daylight basement, flat roof, 30.5x60.75ft, shaped parapet three-bay facade facing southwest, brick pilasters, medallion and name block, tall narrow multipaned sash side bays, side casements with transoms, basement windows, broad front stairs. Photos: looking northeast (facade/stairs), east and south elevations.

## Match decision

REJECTED nearest 74167c00 (12.6m, 26.3x10.4m, long axis NW-SE) as wrong building: documented 9.3x18.5m with SW facade requires long axis NE-SW. Chosen 1c066676 (22.8m, 20.9x9.2m, long axis NE-SW) by dimension/orientation convergence; assumptive flag. Note 74167c00 also appears as a Chase House candidate - not used for either.
Confidence: medium (assumptive, dimension/orientation). Candidate score 17.2, dist 22.8m,
area 192.5m2, Overture height 4.790175437927246.
Anchor = footprint ring vertex-mean (-114.313141125, 43.522191325), never the NRHP point
(-114.31332929999996, 43.52239855900007).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 119°,
   see sculpt.py), roof/tower massing per nomination; additions/merged mass
   demoted or inset at documented scale where noted.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos;
   unseen faces kept plain or minimally fenestrated, no invented grids.
3. Refinement: bands/cornices/parapets, chimneys, porch/balcony/steps,
   crosses/finials as documented; lettering not modelled.

Heights eave 6.6 m / total 7.3 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.55, 0.28, 0.2, 1], roof [0.3, 0.26, 0.24, 1], accent [0.85, 0.8, 0.7, 1], texture brick.
Mapillary not used — NPS text/photos were sufficient except where a substitute
source is flagged above.

## Judge reviews

# Independent judge — stage-3 — 08000869 Hailey Masonic Lodge

Method: independent judge (not sculptor); rendered stage-3 in 4 rotations (azimuth 0/90/180/270) and compared with cache-tranche2-2 nomination text/photos sheets (Rialto: placeholder, see below). Wall colour judged from embedded texture average/palette, not the flat-shaded render tan. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; merged/assumptive footprints capped (see note).

## Scores
- massing/roof: 4
- openings/bays: 3.5
- features: 3.5
- materials/color: 4
- footprint fit: 3
- mean: 3.6

## Verdict
PASS

## Largest discrepancy
Shaped parapet, pilasters, medallion/name block are weak; facade reads plainer than photo despite stairs/daylight basement.

## footprintProblem
true — REASSIGNMENT VERIFIED as plausible: nearest 74167c00 correctly rejected on long-axis orientation vs documented 30.5x60.75 ft SW facade; chosen 20.9x9.2 m NE-SW block converges. Still assumptive (22.8 m), footprint capped at 3.
