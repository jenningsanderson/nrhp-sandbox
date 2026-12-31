---
nrhp_ref: '82000266'
name: Budge Cottage
state: idaho
county: bear-lake
city: Paris
address: Center St.
gers_id: fc402739-d45a-4d0e-bf2f-c268a90806d1
overture_version: 2
status: finished
held_reason: null
lon: -111.405515
lat: 42.2271738
eave_height_m: 3.1
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000266.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000266.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000266
sculpt: sculpt.py
anchor:
  lon: -111.405515
  lat: 42.2271738
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000bebf417bf5d95bc08cbfed09121d4540d1782288f3d95bc0a41b6151111d4540ba6a9e23f2d95bc096d1c8e7151d45404d66bcadf4d95bc030d80ddb161d4540bebf417bf5d95bc08cbfed09121d4540
  bbox:
  - -111.405608
  - 42.227091
  - -111.405404
  - 42.22726
footprint_problem: none
publishable: true
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000266 — Budge Cottage

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate). No stage-4 (judge gate
has not run). Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

Late-1880s simple rectangular shiplap frame cabin, gabled roof lateral ridge, hall-and-parlor openings entry centered long side flanked by windows, stone foundation, ornament elaborated: pedimentally-gabled outset porch on turned posts free+engaged with turned side balusters, molded window heads, undereave bed molding in gables, corner framing, one chimney at left end. Photo from southeast (derelict).

## Match decision

Only candidate within 400m: score 29.0 dist 11.0m but area 194.7m2 rotated 16.8x18.7m polygon far larger than documented small cabin: too-big. Cabin inset at documented scale (~8.5x6m) centred in footprint, demoted. Chosen GERS `fc402739-d45a-4d0e-bf2f-c268a90806d1` v2, score 29.0,
dist 11.0 m, area 194.7 m², Overture release 2026-12-16.0.
Anchor = footprint ring vertex-mean (-111.4055150, 42.2271738), never the NRHP point
(-111.40561032199997, 42.22701078100005).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) 16.8×18.7 m envelope (u east),
   inset at documented scale where footprint is merged/oversize; roof form
   per nomination (true mansard/gambrel where documented).
2. Openings/features: plain dark sash/shop/door/arch openings proud of wall
   at documented counts and bay rhythm; panelized walls.
3. Refinement: bands/cornices, chimneys seated on roofs, porches/balconies
   grounded on posts/piers, dormers, documented features; no floating
   heights, no lettering, no statue/spire substitution.

Heights eave 3.1 m / total 5.6 m from nomination form,
documented dimensions and photo proportion. Palette wall [0.66, 0.58, 0.48, 1],
roof [0.38, 0.34, 0.3, 1], trim (second tone) [0.9, 0.86, 0.78, 1], dark glazing [0.12, 0.16, 0.2, 1],
texture clapboard; wall material white baseColorFactor with tinted
texture. Gaps: Inset scale/orientation from text/photo; footprint identity of site only. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Independent judge — 82000266

Scores: 4/4/4/3/3 = 3.60
Verdict: HELD
Largest discrepancy: The only candidate outline is a rotated 195 m2 polygon far larger than the small cabin, so the footprint match cannot pass despite a good cabin model.
footprintProblem: too-big

Nomination/photo: small rectangular shiplap cabin, lateral gable, centered entry flanked by windows, pedimented outset porch on turned posts, stone foundation, end chimney. Model: hall-and-parlor openings, porch, chimney and weathered shiplap are convincing at documented scale, but it sits centred in an oversized rotated outline.

Method: Section 7 text and nomination photos from the cached tranche2-23/24 evidence were compared with z-buffered, texture-aware renders of candidate.gltf from both front corners, the rear, and aerial/plan, and with the glTF materials/bounding box directly. Categories are Massing/Openings/Features/Materials/Footprint-fit.

Fix round (stage-5, awaiting re-judge; scores/verdict above unchanged): cabin aligned to the rotated outline axis and inset at documented scale with the oversize remainder demoted to a 0.4 m muted footprint plinth; stone foundation, bed molding, corner framing. Saved as rounds/stage-5.gltf, candidate.gltf byte-identical, sculpt.py no-arg reproduction verified; render-verified front/ends/plan (z-buffered, texture-aware).

Final scores: 4/4/4/3/3 = 3.60
Verdict: PASS
Largest discrepancy: Oversize rotated outline remainder remains as a large demoted plinth and walls read white rather than weathered shiplap.
footprintProblem: none

Re-judge: cabin is aligned to the outline axis and inset at documented scale with the oversize remainder demoted to a low muted plinth, lifting the too-big cap to none/FP3; hall-and-parlor openings, pedimented porch, chimney, stone foundation and corner framing are visible.
