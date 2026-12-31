---
nrhp_ref: '83001339'
name: St. Mary's School
state: delaware
county: new_castle
city: Wilmington
address: 502 Pine St.
gers_id: 4109a019-243c-4d36-a74d-b6bc3d28d17c
overture_version: 2
status: finished
lon: -75.54422782500001
lat: 39.738854475
eave_height_m: 11.2
total_height_m: 13.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001339.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001339.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001339
anchor:
  lon: -75.54422782500001
  lat: 39.738854475
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005d990178d5e252c095a01a8a96de43404b6df310d7e252c0fd91d8a491de4340c3ac61d0d3e252c05e5eca0a8fde4340533f6f2ad2e252c0bab07fe893de43405d990178d5e252c095a01a8a96de4340
  bbox:
  - -75.5443766
  - 39.7387403
  - -75.5440775
  - 39.7389691
publishable: true
held_reason: null
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 4.0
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

# 83001339 — St. Mary's School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held (not yet independently judged). No Mapillary used; NPS
nomination text/photos sufficient.

## Match decision

REASSIGNED from top candidate ab4cd062 (score 35.6, 4.4 m, 130.3 m2, unnamed, far below the documented 57x48.5 ft = 257 m2) to candidate 4109a019 named "Elementary Workshop Montessori School" (score 22.7, dist 17.3 m, area 361.0 m2): the nomination itself names the Elementary Workshop as present occupant of this building, and its anchor matches the published school location. Identity confident by occupant name; footprint oversized (see uncertainties).
Chosen GERS 4109a019-243c-4d36-a74d-b6bc3d28d17c v2, score 22.7, dist 17.3 m,
area 361.0 m2, Overture height 7.396309852600098, name 'Elementary Workshop Montessori School',
evidence ['dist 17.3m']. NRHP point [-75.54395268099995, 39.738739114000055] (never the anchor).
Anchor = footprint ring vertex-mean (-75.54422782500001, 39.738854475), unverified.

## Evidence

Text Sec.7: "three-story square building fronting on Pine Street...57 feet wide by 48-1/2 feet long, five bays wide across the facade and four bays on the side...pressed brick...cornice is bracketed, roof line is low-hipped...brick pilasters separating each bay...six-over-six sash windows with segmental arches...low-hipped roof topped with a rectangular base which once supported a cupola...round arch...fanlight...ST. MARY'S SCHOOL 1866". Photos pp.1-6 viewed (facade from west, door detail, church to north).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination text and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/porches/chimneys as documented; lettering not modelled.

Form modelled: Three-story pressed-brick Italianate block modelled at documented 17.4x14.8 m inside the oversized footprint, facade on the NW (Pine St.) edge, 5x4 bays of segmental-arch 6/6 sash, pilasters, bracketed box cornice, low hip roof, cupola base, single-stack chimney, arched centre door with fanlight and datestone plaque.

Heights: eave 11.2 m, total 13.6 m. Eave 11.2 m / hip ridge 12.8 m from three tall stories in Photos pp.1,5; Overture height 7.40 m rejected as below eave.

## Uncertainties / footprint problems

Overture footprint is an 18.8x19.4 m near-square (361 m2) vs documented 17.4x14.8 m (257 m2): model is inset from the SE/rear edge to the documented depth, leaving a footprint strip at the rear; anchor unverified. Overture height 7.40 m is below a three-story eave and was not used. Fire escapes not modelled.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring. Rendered with
pipeline/render_gltf_png.py and viewed; obvious errors fixed before
stage-3 was finalised.

## Judge reviews

# Judge NJ21 (separate critical judge, did not sculpt) — 83001339 St. Mary's School
Final scores: 4/4/3.5/4/3 = 3.7
Verdict: PASS
Largest discrepancy: Overture footprint (361 m2) far exceeds documented 57x48.5 ft (257 m2); model correctly inset to documented depth, leaving an unexplained rear footprint strip.
footprintProblem: too-big

Justification: Massing/roof 4 — 3-story 17.4x14.8 m block, low hip, cupola base and single-stack chimney match text/photos. Openings/bays 4 — regular 5-bay facade x 4-bay sides, tall arched sash, centre round-arch door/fanlight and datestone; arch heads read rounder than the documented segmental arches, rear door arrangement inferred. Features 3.5 — pilasters, bracketed box cornice and datestone present; brick frieze/modillion pattern and fire escapes omitted. Materials/color 4 — pressed-brick palette WALL [0.42,0.24,0.2] brick texture (embedded texture avg RGB 105,59,50; wall has baseColorTexture, no baseColorFactor, so the beige in the flat render is a renderer default, not the model), cream trim vs sandstone/white sash slightly warm. Footprint fit 3 — documented size honoured inside an oversized footprint, anchor unverified.
Identity: Confident — reassigned footprint is named for the Elementary Workshop, the occupant the nomination itself places in this building; form/bays/dimensions corroborate. Not the neighbouring church.
