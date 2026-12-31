---
nrhp_ref: 82001668
name: Freese's Tavern
state: new-hampshire
county: carroll
city: Moultonborough
address: Main St.
gers_id: f3a127a5-6699-4001-84de-ddc4ad139037
overture_version: 2
status: finished
lon: -71.39693621
lat: 43.754880150000005
eave_height_m: 6.8
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001668.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001668.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001668
sculpt: sculpt.py
anchor:
  lon: -71.39693621
  lat: 43.754880150000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000013ad269966d951c02ad9fb9ea2e04540dd7c23ba67d951c082a8fb00a4e045407192e68f69d951c0b43808dfa0e04540cb53b18c68d951c0f056f1a19fe04540d7a546e867d951c0b40af6baa0e04540134e661767d951c0f689f2bb9fe0454041fadcbf68d951c0a4f32be79ce0454025ea059f66d951c004c01d4d9ae04540b57faf3264d951c0bb2fc26f9ee04540a8f6330667d951c018b6c1e4a1e0454013ad269966d951c02ad9fb9ea2e04540
  bbox:
  - -71.397068
  - 43.7547089
  - -71.3967406
  - 43.755005
publishable: true
held_reason: null
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: e58e7eb5-c6f3-45f1-8f5e-e5ef7f3d3dd2
  judge_agent: a16e8c90-dc57-4241-82c7-734f8dfd55db
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001668 — Freese's Tavern

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: confident (score>=34, complex/merged footprint flagged); awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

2.5-story braced-frame gable clapboard tavern c.1780; north+east front shed porches, 2nd floor 3 windows 9/6 each east/north, south blank below attic intersected by shed stable wing (3 large glazed doors, 3 windows above), gables 2 attic 6/6, asphalt roof, 2 brick chimneys; 1.5-story office c.1870 north corner, 1950s wings northwest. Photos: Old Country Store sign on main gable, stable wing foreground, porches; rear view long wing.

## Match decision

Chosen f3a127a5 v2 score35.1 dist4.9m area373.3 complex footprint. Rejected 283ebac1 east fragment, 05dd62bf named 'The Old Country Store' 737.1m2 NE merged/neighbour complex (sign is on tavern in photo but footprint is oversize NE), post office south. Complex/merged extent flagged in model.
Anchor = footprint ring vertex-mean (-71.39693621, 43.754880150000005), never the NRHP point
(-71.39682924499994, 43.75494764200005). Identity: confident (score>=34, complex/merged footprint flagged).

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at 45°, U -11.7..9.1, V -15.950000000000001..10.73), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   and material palette per evidence. Eave 6.8 m, total 10.0 m
   (tower/cupola may exceed total where noted in sculpt.py).

5. Fix round (stage-5, judge HELD 3.20): Old Country Store sign board added on the east main gable (dark board + light panel + brackets; lettering not modelled); north shed porch rebuilt as sloped shed roof on 5 posts with deck/rail and a matching east shed porch wrapping the gable end on 4 posts. Regression/detail: upper/lower window rows and attic 6/6 pairs moved onto the actual main-block walls/gables (footprint-extent faces floated clear of the tavern), keeping regular 3-window rhythm; stable-wing windows above the glazed doors added. Complex footprint extent unchanged and still flagged.

## Judge reviews

# Judge review — 82001668 Freese's Tavern
Judge agent: a16e8c90-dc57-4241-82c7-734f8dfd55db (separate judge)
Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Add Old Country Store sign board and north/east shed porches with posts
footprintProblem: complex
2.5-story tavern, stable wing with 3 glazed doors, office wing, chimneys and attic windows present.
Sign on main gable (photo identity cue) absent; shed porches reduced to one slab.
Complex footprint with merged neighbours rejected; extent still complex, fit at minimum.

## Re-judge after stage 5
Re-judge scores: 3/4/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Complex footprint extent still includes merged neighbours
footprintProblem: complex
Old Country Store sign board added on east gable and north/east shed porches rebuilt as sloped roofs on posts with deck/rail.
Upper/lower windows moved onto actual tavern walls keeping regular 3-window rhythm — a regression fix, not added complexity. Improvement +0.40 over prior 3.20.
