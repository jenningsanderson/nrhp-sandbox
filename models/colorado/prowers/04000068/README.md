---
nrhp_ref: 04000068
name: Holly SS Ranch Barn
state: colorado
county: prowers
city: Holly
address: 407 West Vinson
gers_id: 94de2216-8104-46c7-95f2-8712f7089233
overture_version: 4
status: finished
held_reason: null
lon: -102.1230701
lat: 38.048830249999995
eave_height_m: 4.8
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000068.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000068.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000068
sculpt: sculpt.py
anchor:
  lon: -102.1230701
  lat: 38.048830249999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f37e92f1de8759c013e346db420643403f6f2a52e18759c01fa56d5743064340d4cf40d1e18759c022eb5f483d06434088dfa870df8759c0162939cc3c064340f37e92f1de8759c013e346db42064340
  bbox:
  - -102.1231578
  - 38.0487304
  - -102.1229824
  - 38.0489301
publishable: true
footprint_problem: none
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

# 04000068 — Holly SS Ranch Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF in cache)

One-and-a-half-story limestone barn, modified rectilinear/L plan with tack room northeast corner, gabled roof wood shingles with corrugated metal overlay. Overall length 68 ft, south width 28.5 ft, north width with tack room 41.5 ft, tack room 13×21 ft. Stone walls nearly two feet thick, arched limestone doorways with rectangular sliding wood doors, rectilinear south aisle entry, open hayloft above transverse-crib lower level.

## Match decision

Score 39.4 at 0.6 m, margin 39.4; footprint 20.6×12.8 m matches 68 ft length and L width.
Chosen GERS `94de2216-8104-46c7-95f2-8712f7089233` v4, score 39.4, dist 0.6 m,
area 266 m², sources Microsoft ML Buildings, Overture height 3.5064079761505127.
Anchor = footprint ring vertex-mean (-102.1230701, 38.048830249999995), never the NRHP point [-102.12314798099999, 38.04884798100005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 20.6×12.8 m block (u at 82.6°, front W), stone gabled barn + NE tack-room wing.
2. Openings/features: arched sliding doors, south entry, loft openings.
3. Refinement: stone band, tack wing roof.

Heights eave 4.8 m / total 8.8 m — Eave 4.8m/total 8.8m ridge from 1.5-story loft form; Overture 3.51m low.
Gaps/inference: Corral/foundation remains not modelled. Mapillary not used.

## Judge reviews

# Independent judge — prowers/04000068

Judge did not sculpt this building. Compared candidate.gltf render (pipeline/render_gltf_png.py) against README Section 7 evidence and NPS photos cache where available.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: L-plan tack-room wing and sliding-door/loft detail coarse; metal-over-shingle roof generic.
footprintProblem: none
Pass bar: mean>=3.5, no category<3, footprint>=3.
