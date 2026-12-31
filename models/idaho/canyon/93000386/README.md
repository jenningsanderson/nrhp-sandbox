---
nrhp_ref: '93000386'
name: Beale, F. F., House
state: idaho
county: canyon
city: Caldwell
address: 1802 Cleveland Blvd.
gers_id: b9b03cb7-d217-4c39-9663-4dc625686c17
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
footprintProblem: wrong-shape
identity_confidence: high
lon: -116.679360667
lat: 43.656845333
eave_height_m: 6.2
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000386.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000386.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000386
sculpt: sculpt.py
anchor:
  lon: -116.679360667
  lat: 43.656845333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000008d463eaf782b5dc05c21acc612d4454056b77a4e7a2b5dc0f5f3a62215d445404432e4d87a2b5dc06d58535914d44540c139234a7b2b5dc0b404190115d445406dab59677c2b5dc0d2510e6613d445402733de567a2b5dc0f2d24d6210d445408d463eaf782b5dc05c21acc612d44540
  bbox:
  - -116.679468
  - 43.65675
  - -116.679241
  - 43.656895
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000386 — Beale, F. F., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint/massing), `stage-2.gltf`
(openings/features), `stage-3.gltf` (materials candidate, = candidate).
No stage-4: the judge gate scores stage 3. Status held: awaiting
independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

two-story frame cross-gabled Tudor Revival, main rectangle 29x37ft, east music-room projection 9x18ft single-story shed roof banked windows (2 front/4 side/3 rear) with front door, west attached garage 12x22ft hipped roof, small front porch west corner under extended gable, front bank of four 6/9 sash, front gable four 6/6 in pairs + attic vent, east gable similar pairs, rear shed dormer sleeping porch long row, west round-arch stair window, clapboard first floor / wood shingle second, wood shingle roof, concrete foundation. Photos front/east/rear/west.

## Match decision

candidate dist0.8m area153m2; documented main+music+garage footprint sums to outline scale, ML hexagon simplified to documented rectangles.
Anchor = footprint ring vertex-mean (-116.679360667, 43.656845333), never the NRHP point
(-116.67928127999994, 43.65686303700005). Overture 2026-12-16.0, GERS b9b03cb7-d217-4c39-9663-4dc625686c17 v2,
score 39.2, dist 0.8m, area 152.7m2.
footprintProblem: wrong-shape. Identity confidence: high.

## Model / stages / palette / heights

1. Massing: footprint-rooted form at frame u 0deg (see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos; plain sash, dark glazing, bars only where documented.
3. Refinement: bands/cornices, chimneys, porch/steps, crosses/awnings as documented; lettering not modelled.

Heights eave 6.2 m / total 9.6 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall [0.34, 0.26, 0.2, 1], roof [0.26, 0.23, 0.21, 1], accent [0.10, 0.14, 0.18, 1], texture clapboard.
Gaps: exact siding colour from B/W photos inferred dark brown; rear sleeping-porch glazing simplified. Mapillary not used — nomination text/photos were sufficient.

## Stage-5 fix (judge HELD round)

Sash reduced to documented scale (front bank/pairs 0.68m wide, music-room bank 0.72m); siding lightened from inferred near-black [0.34,0.26,0.20] to mid warm grey-brown [0.55,0.46,0.37] (B/W photos only, no documented colour; texture is light pattern x baseColorFactor, checked in candidate materials); chimney embedded through roof slope with cap. Documented rectangles retained (main 29x37ft, music room 9x18ft, garage 12x22ft) - ML hexagon not modelled.
`rounds/stage-5.gltf` = `candidate.gltf` (clean no-args sculpt.py, FOOTPRINTS ring-mean anchor unchanged). Rendered 4 azimuths; no floating parts; plain sash, dark glazing [0.10,0.14,0.18]. Awaiting independent re-judge; JUDGE.md unchanged.

## Judge reviews

Scores: 4/3.5/3.5/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: ML hexagon simplified to documented rectangles; oversize plain sash and inferred near-black siding
footprintProblem: wrong-shape
Final scores: 4/3/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: ML hexagon simplified to documented rectangles (wrong-shape cap); front gable sash pairs barely read under dominant roof
footprintProblem: wrong-shape
