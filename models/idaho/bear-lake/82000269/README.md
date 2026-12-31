---
nrhp_ref: '82000269'
name: Cole House
state: idaho
county: bear-lake
city: Paris
address: SW of Paris
gers_id: f326c581-b1e5-4df6-9ae6-8cfe2726bdb3
overture_version: 1
status: finished
held_reason: null
lon: -111.410174
lat: 42.216528
eave_height_m: 3.5
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000269.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000269.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000269
sculpt: sculpt.py
anchor:
  lon: -111.410174
  lat: 42.216528
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b62e35423fda5bc0f5d72b2cb81b4540fca6b05241da5bc0f5d72b2cb81b4540fca6b05241da5bc020d3da34b61b4540b62e35423fda5bc020d3da34b61b4540b62e35423fda5bc0f5d72b2cb81b4540
  bbox:
  - -111.410237
  - 42.216498
  - -111.410111
  - 42.216558
footprint_problem: one-of-several
publishable: true
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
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

# 82000269 — Cole House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate). No stage-4 (judge gate
has not run). Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

1880s vacant hillside house SW of Paris facing north, amply-proportioned mansard-roofed I-house: main story uncoursed stone stuccoed facade exposed east end, attic framed shiplap to third height then sharply flared mansard, segmentally-arched facade openings central door windows either side matched by gable-headed door/windows attic level, east end doubled windows segmental arch + gable outset in brick, one interior brick chimney, square frame cabin unit right rear and saddle-notched log outbuilding SE unmodelled. Photo from northeast.

## Match decision

Chosen score 26.6 dist 13.4m area 68.9m2 10.4x6.6m I-house rectangle converges with photo proportions; only near candidate. Rear cabin/log outbuilding not in footprint: one-of-several. Chosen GERS `f326c581-b1e5-4df6-9ae6-8cfe2726bdb3` v1, score 26.6,
dist 13.4 m, area 68.9 m², Overture release 2026-12-16.0.
Anchor = footprint ring vertex-mean (-111.4101740, 42.2165280), never the NRHP point
(-111.41038928299997, 42.216456476000076).
footprintProblem: one-of-several

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) 10.4×6.6 m envelope (u east),
   inset at documented scale where footprint is merged/oversize; roof form
   per nomination (true mansard/gambrel where documented).
2. Openings/features: plain dark sash/shop/door/arch openings proud of wall
   at documented counts and bay rhythm; panelized walls.
3. Refinement: bands/cornices, chimneys seated on roofs, porches/balconies
   grounded on posts/piers, dormers, documented features; no floating
   heights, no lettering, no statue/spire substitution.

Heights eave 3.5 m / total 6.4 m from nomination form,
documented dimensions and photo proportion. Palette wall [0.62, 0.58, 0.52, 1],
roof [0.3, 0.28, 0.28, 1], trim (second tone) [0.84, 0.78, 0.68, 1], dark glazing [0.12, 0.16, 0.2, 1],
texture stone; wall material white baseColorFactor with tinted
texture. Gaps: Attic dormer-door rhythm from text; rear units unmodelled. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Independent judge — 82000269

Scores: 2/3/2/3/4 = 2.80
Verdict: HELD
Largest discrepancy: The sharply flared mansard attic is replaced by a shallow hipped roof with tiny dormers, making the tall I-house squat.
footprintProblem: one-of-several

Nomination/photo: amply proportioned mansard I-house, uncoursed stuccoed stone main story, framed attic under a flared mansard, segmental-arch facade openings matched by gable-headed attic openings, doubled east windows. Model: stone rectangle, arched openings and footprint size fit, but ashlar texture, shallow hip and token dormers lose the defining mansard form.

Method: Section 7 text and nomination photos from the cached tranche2-23/24 evidence were compared with z-buffered, texture-aware renders of candidate.gltf from both front corners, the rear, and aerial/plan, and with the glTF materials/bounding box directly. Categories are Massing/Openings/Features/Materials/Footprint-fit.

Fix round (stage-5, awaiting re-judge; scores/verdict above unchanged): mansard rebuilt as true sharply flared two-slope profile; gable-headed dormers enlarged breaking the flare incl. east outset; wall texture changed ashlar/stone to flat stucco. Saved as rounds/stage-5.gltf, candidate.gltf byte-identical, sculpt.py no-arg reproduction verified; render-verified front/ends/plan (z-buffered, texture-aware).

Final scores: 4/3/4/3/4 = 3.60
Verdict: PASS
Largest discrepancy: Flat stucco loses the uncoursed stone texture and the rear outbuilding is absent.
footprintProblem: one-of-several

Re-judge: sharply flared two-slope mansard and enlarged gable-headed dormers breaking the flare are clearly visible over segmental-arched openings; footprint size fits, outbuilding omission is one-of-several (not a cap).
