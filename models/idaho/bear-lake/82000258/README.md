---
nrhp_ref: '82000258'
name: Allred, Ezra, Bungalow
state: idaho
county: bear-lake
city: Paris
address: 93 Center St.
gers_id: e3f95a20-a0ba-4c66-aa02-95dc8f669db9
overture_version: 2
status: finished
held_reason: null
lon: -111.40363
lat: 42.2266185
eave_height_m: 3.4
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000258.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000258.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000258
sculpt: sculpt.py
anchor:
  lon: -111.40363
  lat: 42.2266185
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000abafae0ad4d95bc0a7cea3e2ff1c4540abafae0ad4d95bc0815ce2c8031d4540f2272a1bd6d95bc0815ce2c8031d4540f2272a1bd6d95bc0a7cea3e2ff1c4540abafae0ad4d95bc0a7cea3e2ff1c4540
  bbox:
  - -111.403693
  - 42.226559
  - -111.403567
  - 42.226678
footprint_problem: none
publishable: true
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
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

# 82000258 — Allred, Ezra, Bungalow

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate). No stage-4 (judge gate
has not run). Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

ca.1910 1.5-story buff-brick/frame bungalow, ample rectangular plan, broad front-facing (north) gable, large shed dormer east roof slope with truncated double-door openings, inset porch left front on single battered pillar, shallow 1-story hip-roofed rear ell (frame porch east, brick basement access west), shallow half-hexagonal bay east side near front, cast-stone sills/lintels, slat-and-strip gable/dormer covering, lattice gable apron, triple sash attic windows in gable face, filled eaves with stylized returns. Photo from northeast.

## Match decision

Point-in-footprint score 90.0 dist 0.0m area 136.6m2, 10.4x13.2m rectangle = house incl. rear ell. Chosen GERS `e3f95a20-a0ba-4c66-aa02-95dc8f669db9` v2, score 90.0,
dist 0.0 m, area 136.6 m², Overture release 2026-12-16.0.
Anchor = footprint ring vertex-mean (-111.4036300, 42.2266185), never the NRHP point
(-111.40366890799999, 42.22661236400006).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) 10.4×13.2 m envelope (u east),
   inset at documented scale where footprint is merged/oversize; roof form
   per nomination (true mansard/gambrel where documented).
2. Openings/features: plain dark sash/shop/door/arch openings proud of wall
   at documented counts and bay rhythm; panelized walls.
3. Refinement: bands/cornices, chimneys seated on roofs, porches/balconies
   grounded on posts/piers, dormers, documented features; no floating
   heights, no lettering, no statue/spire substitution.

Heights eave 3.4 m / total 6.9 m from nomination form,
documented dimensions and photo proportion. Palette wall [0.72, 0.58, 0.42, 1],
roof [0.32, 0.26, 0.22, 1], trim (second tone) [0.9, 0.86, 0.78, 1], dark glazing [0.12, 0.16, 0.2, 1],
texture brick; wall material white baseColorFactor with tinted
texture. Gaps: Porch inset at NW, bay/dormer proportions from photo; unseen west/rear rhythm follows documented openings. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Independent judge — 82000258

Scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: The inset front porch and its battered pillar are barely legible compared with the photo.
footprintProblem: none

Nomination/photo: 1.5-story buff-brick bungalow, broad front gable with triple attic sash, large shed dormer, inset porch on a battered pillar, half-hexagonal east bay, hip-roofed rear ell. Model: front gable/triple window, dormer, bay, rear ell, brick/shingle palette and rectangular footprint all read correctly; porch detail is the main simplification.

Method: Section 7 text and nomination photos from the cached tranche2-23/24 evidence were compared with z-buffered, texture-aware renders of candidate.gltf from both front corners, the rear, and aerial/plan, and with the glTF materials/bounding box directly. Categories are Massing/Openings/Features/Materials/Footprint-fit.
