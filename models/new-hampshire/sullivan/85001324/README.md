---
nrhp_ref: 85001324
name: Williamson House
state: new-hampshire
county: sullivan
city: Goshen
address: Messer Rd.
gers_id: eea5d86a-cf88-4677-994f-b69caef30b0c
overture_version: 2
status: finished
lon: -72.1132952
lat: 43.333505
eave_height_m: 4.2
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001324.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001324.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001324
sculpt: sculpt.py
anchor:
  lon: -72.1132952
  lat: 43.333505
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f83768af3e0752c09bc530ccaeaa4540aac8320e3f0752c0a57be761b2aa45406d8d08c6410752c06a0712cab1aa4540bbfc3d67410752c05f515b34aeaa4540f83768af3e0752c09bc530ccaeaa4540
  bbox:
  - -72.1133895
  - 43.3334413
  - -72.113201
  - 43.3335688
publishable: true
held_reason: null
footprint_problem: merged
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
  sculptor_agent: 91b43ba4-17e2-4eb4-9131-0676409844f7
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001324 — Williamson House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate; stage 4 was the judge gate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

c.1850 1.5-story knee-wall house, main 38x30ft 5x4 bays clapboard granite foundation 6/6 plain surrounds; entrance in ell 31x30ft 4x3 recessed for porch; sugar house behind, barn across Messer Rd. Photo north+west: tall gable main, ell lower left, chimney, shutters. Sketch map: house east of Messer Rd, barn west, sugar house NE.

## Match decision

Chosen eea5d86a score46.3 dist23.7m polygon-overlap area165.1m2 height7.0m, east of road per sketch; confident. Rejected fa76562b 201m2 NE (sugar-house/outbuilding position), 2620775b 312m2 west across road = barn.
Anchor = footprint ring vertex-mean (-72.1132952, 43.3335050), never the NRHP point [-72.11336765501662, 43.33322710283096].

## Model / stages / heights

1. Massing: footprint-rooted blocks/roofs per nomination dimensions, u at 8.0°.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: chimneys, bands, steps, dormers/porch/tower detail as documented; lettering not modelled.
5. Fix round (stage-5, awaiting re-judge): walls darkened to photo facade with dark shutters on main and ell fronts; gable end corrected to two-over-two (was three windows + attic row); ell lowered (eave 3.4→3.1 m, ridge 6.0→5.4 m) with foundation band/corner board to un-muddle main/ell overlap.

Heights eave 4.2 m / total 7.6 m (knee-wall 1.5-story; Overture height 7.0m corroborates ridge ~7.6). Unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos sufficient.
6. Fix (stage-6, re-judge HELD 3.40): ell shifted 0.5 m forward and lowered (eave 3.1->2.95, ridge 5.4->5.05) so ell roof meets main front slope as a readable valley instead of parallel overlapping planes, porch/shutters moved with it; blank rear given main five-bay 6/6 rhythm plus ell rear windows. Merged-footprint overlap compression remains noted.

## Judge reviews

# Judge review — 85001324 Williamson House
Judge agent: separate judge (b78140e8-ed1c-4216-9836-0eddd6b5b573)
Scores (massing/openings/features/materials/footprint):
Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Darken walls/add shutters per photo and fix gable-end rhythm (modelled three windows + attic row vs photo two-over-two).
footprintProblem: merged

Knee-wall main block with tall gable, lower recessed ell with porch entrance and chimney follow nomination/sketch siting.
Main front five windows present; ell porch columns/steps included.
Overlapping main/ell massing is muddled in render; wall colour too light against dark photo facade.
East-of-road footprint with height convergence is credible; sugar house/barn correctly excluded.

## Re-judge after stage 5
Re-judge scores: 3/3/4/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Main/ell roofs still overlap muddily and rear elevations are blank within the merged footprint.
footprintProblem: merged
Independent re-judge: darkened walls, regular dark shutters, corrected two-over-two gable end and lowered ell are improvements with no window-regularity regression vs stage 3.
Knee-wall main, ell porch entrance and chimney follow the photo, but intersecting main/ell roof planes still obscure the junction.
Mean improves 3.00 -> 3.40, below the pass bar.

## Re-judge after stage 6
Re-judge scores: 3/4/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Merged-footprint overlap compression remains; ell rear windows are crowded on the short exposed segment.
footprintProblem: merged
Independent re-judge: candidate==stage-6 verified; ell shifted forward/lowered so its roof meets the main front slope as a readable valley, and blank rear given regular main five-bay rhythm plus ell rear windows.
Dark walls/shutters, two-over-two gable end, knee-wall main and ell porch retained with no window-regularity regression vs stage 3. Mean improves 3.40->3.60 and meets pass bar.
