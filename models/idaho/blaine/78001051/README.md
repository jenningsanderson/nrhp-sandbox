---
nrhp_ref: '78001051'
name: Pound, Homer, House
state: idaho
county: blaine
city: Hailey
address: 314 2nd Ave., S.
gers_id: 5b9ab153-9e32-400b-b9c0-66823c95ca01
overture_version: 5
status: held
held_reason: held pending review
lon: -114.31065956249999
lat: 43.518171975
eave_height_m: 3.4
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001051.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001051.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001051
sculpt: sculpt.py
anchor:
  lon: -114.31065956249999
  lat: 43.518171975
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000051f4c0c7e0935cc09ef820ba56c24540a314be08e4935cc0e7b0564854c24540f72cbe57e3935cc04d68925852c24540b09701c2e2935cc035b0fac852c245407a11120ee2935cc0cbebd2d050c245407b174a81e0935cc0c45675fb51c24540e63dce34e1935cc09a5bc6f253c24540a50cc116e0935cc06ff085c954c2454051f4c0c7e0935cc09ef820ba56c24540
  bbox:
  - -114.3107931
  - 43.5180913
  - -114.3105523
  - 43.5182717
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

# 78001051 — Pound, Homer, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Modest one-and-one-half-story frame Ezra Pound birthplace, shiplap siding, L-shaped plan, gabled roof, double-hung sash, later picture windows front, plaque below front gable window, no additions. Photo: front and side from northwest, iron fence.

## Match decision

Top candidate score 39.7 at 0.3m L/notched outline area 197m2 matching L-plan; rejected rectangular 158m2 house 3.1m away (score 36.9, small margin - plan shape decides).
Confidence: medium-high. Candidate score 39.7, dist 0.3m,
area 197.2m2, Overture height 6.44780158996582.
Anchor = footprint ring vertex-mean (-114.31065956249999, 43.518171975), never the NRHP point
(-114.31058698699997, 43.51812023400004).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 27°,
   see sculpt.py), roof/tower massing per nomination; additions/merged mass
   demoted or inset at documented scale where noted.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos;
   unseen faces kept plain or minimally fenestrated, no invented grids.
3. Refinement: bands/cornices/parapets, chimneys, porch/balcony/steps,
   crosses/finials as documented; lettering not modelled.

Heights eave 3.4 m / total 6.2 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.92, 0.9, 0.85, 1], roof [0.45, 0.42, 0.4, 1], accent [0.35, 0.35, 0.38, 1], texture clapboard.
Mapillary not used — NPS text/photos were sufficient except where a substitute
source is flagged above.

## Judge reviews

# Independent judge — stage-3 — 78001051 Pound, Homer, House

Method: independent judge (not sculptor); rendered stage-3 in 4 rotations (azimuth 0/90/180/270) and compared with cache-tranche2-2 nomination text/photos sheets (Rialto: placeholder, see below). Wall colour judged from embedded texture average/palette, not the flat-shaded render tan. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; merged/assumptive footprints capped (see note).

## Scores
- massing/roof: 3.5
- openings/bays: 3
- features: 3
- materials/color: 4
- footprint fit: 4
- mean: 3.5

## Verdict
PASS

## Largest discrepancy
Front picture windows/plaque and 1.5-story gable detail are weak; roof planes dominate the modest house.

## footprintProblem
false — L/notched outline decides over rectangular neighbour at 0.3 m; identity plausible.
