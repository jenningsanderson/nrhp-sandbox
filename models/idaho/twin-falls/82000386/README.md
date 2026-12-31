---
nrhp_ref: '82000386'
name: McCollum, Robert, House
state: idaho
county: twin-falls
city: Twin Falls
address: 708 E. Shoshone St.
gers_id: 5ca6541c-b987-4289-bce3-46c800efbb62
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.464072575
lat: 42.559938125
eave_height_m: 3.3
total_height_m: 5.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000386.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000386.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000386
sculpt: sculpt.py
anchor:
  lon: -114.464072575
  lat: 42.559938125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000dae731cab39d5cc0e876e569af474540201b92a4b59d5cc06c8f83b7ac4745404514eef0b29d5cc0e5d18db0a847454034812216b19d5cc0f678c663ab474540dae731cab39d5cc0e876e569af474540
  bbox:
  - -114.4642116
  - 42.5598355
  - -114.4639335
  - 42.5600407
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 3.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000386 — McCollum, Robert, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate);
no stage-4 (judge gate scores stage 3; stage 5 is the first fix round).
Status held: stage-3 judge HELD (see Judge reviews); stage-6 fix awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

Robert McCollum House, 708 E Shoshone: one-story wood-frame Western Stick bungalow, multi-gabled cedar-shingle roof extending beyond walls, double bargeboard, exposed slatted rafters/purlins, low gables on double knee braces, quadrupled porch posts on brick piers, stucco gable ends, redwood siding, sculptured-rafter arbor one side, living-room picture windows flanked by twelve-light double-hung sashes, multi-light front door. Photo from west: cross gables, deep porch.

## Match decision

Chosen 5ca6541c v4 score90 point-in-footprint area249.1m2 19.3x13.0m. Rejected merged 72bf1752 1717m2.
Anchor = footprint ring vertex-mean (-114.464072575, 42.559938125), never the NRHP point
(-114.46411223199999, 42.559909453000046).
Overture 2026-12-16.0, GERS 5ca6541c-b987-4289-bce3-46c800efbb62 v4, score 90.0,
dist 0.0m, area 249.1m2.
footprint_problem: none

## Model / rounds / palette / heights

1. Massing: footprint-rooted 17.5x11.5 m model on footprint axes
   (u/front width at 134.9°, centre offset CU=0.0, CV=0.0),
   roof/tower massing per nomination.
2. Openings/features: documented bay/window/door counts per Section 7/photos,
   plain dark sash (accent), no invented grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, cupolas/silos
   as documented; lettering not modelled.

5. Stage-5 fix (2026-12-31, worker): Cross gables lowered/split to photo pitch with deep overhangs, exposed rafter ends and knee-brace blocks; full porch on quadrupled posts on brick piers; stucco (trim-mat) gable triangles, picture window flanked by sash, multi-light door with transom, sculptured-rafter arbor on the east side; rear fenestrated. Roof slabs no longer swallow the walls. Openings are plain dark sash (accent) built as quad strips — no fan X/star, no invented grids; roof slopes are single quads (no panel zigzag/slab dominance); explicit face normals so inset openings sit flush, not floating. footprint_problem: none — no cap; documented bungalow fits the matched footprint.

Heights eave 3.3 m / total 5.5 m from nomination form,
documented dimensions/stories and photo proportion.
Wall [0.62, 0.5, 0.38, 1], roof [0.45, 0.38, 0.3, 1], accent [0.1, 0.14, 0.18, 1] (dark sash), texture clapboard.
Gaps: Arbor/rafter detail simplified to brackets; stucco gables via trim triangles in roof helper palette limit. Mapillary not used — NPS text/photos were sufficient
(Rogerson photos are embedded in its Text PDF; its Photos PDF is a placeholder).

## Judge reviews

Stage-3 independent judge (2026-12-30): HELD, scores 2/2.5/2.5/3/4 = 2.80. Largest discrepancy: Massive brown roof slabs swallow Western Stick bungalow and porch. Full text in `JUDGE.md` (unchanged by the fix worker).

Stage-5 fix applied 2026-12-31 addressing the judge's fix instructions; awaiting independent re-judge. Quality remains held with the stage-3 scores above until re-judged — no new scores claimed. footprint_problem: none — no cap; documented bungalow fits the matched footprint.

## Fix round (stage 6, 2026-12-31)

Intersecting roof slabs reduced (overhangs trimmed), deep porch quadrupled posts/brick piers enlarged, picture window given plain mullions, double bargeboard and knee braces added on the cross gable, arbor retained.

Common stage-6 correction (all tranche 2-11 models): every planar wall/roof/gable quad is panelized into <=1.25 m coplanar panels and openings/outset bands sit prouder, so painter/centroid-sorted renders no longer mis-sort building-size quads as colliding slabs or triangular/floating openings (geometry unchanged, panels are not features); wall colour now reads via baseColorFactor (write_model stage=6, texture_from_stage=3, wall_color_from_stage=3) instead of beige textured default; plain flat/segmental sash, dark glazing accent [0.10,0.14,0.18], no X/star grids. Rendered 4 azimuths and compared with stage-5 and nomination evidence; no regression in massing/opening regularity. Status remains held pending independent re-judge; no new scores claimed.
