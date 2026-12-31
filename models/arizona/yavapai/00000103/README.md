---
nrhp_ref: '00000103'
name: Ash Fork Maintenance Camp
state: arizona
county: yavapai
city: Ash Fork
address: Old Rte. 66-West end
gers_id: f22451d6-bd7f-40ba-a768-f5a1e39fc423
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.49204703
lat: 35.2228456
eave_height_m: 6.2
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000103.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000103.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000103
sculpt: sculpt.py
anchor:
  lon: -112.49204703
  lat: 35.2228456
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000972a07697c1f5cc0723788d68a9c41400cc2267c801f5cc0d8648d7a889c41408f615ffc7e1f5cc047d73b92819c4140e529abe97a1f5cc0e0a936ee839c4140972a07697c1f5cc0723788d68a9c4140
  bbox:
  - -112.4922171
  - 35.2227042
  - -112.491877
  - 35.222987
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00000103 — Ash Fork Maintenance Camp #1

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: identity_held: oversize named footprint; main block modelled within it, awaiting re-judge. No judge scores claimed.

## Evidence

Two-story barn-like steel-frame maintenance building: concrete foundation, red Moenkopi sandstone first story, corrugated sheet-metal second story and roof, steel casement windows, large sliding shop doors, metal shed attached east/rear. Photos 1-2 viewed (front gable, 3 large upper windows, central ground door).

## Match decision

Chosen GERS `f22451d6-bd7f-40ba-a768-f5a1e39fc423` v2, score 29.1, dist 10.9 m,
area 593.1 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. Nearest named 'Ash Fork Route 66 Gift Shop and Visitor Center' 593m2 is larger than main block (includes attached shed/yard mass); modelled 18x22m main block within it, identity_held merged/oversize. Rejected 366m2 neighbour as unnamed/smaller.
Anchor = footprint ring vertex-mean (-112.49204703, 35.22284560), never the NRHP point [-112.49179038699998, 35.22270784800003].

## Model / stages / palette / heights

1. Massing: modelled 18×22 m block on footprint axes (u at 180°, front at +v, centre offset 0,0 m), roof form per evidence; cross-gables kept distinct where documented.
2. Openings/features: bay rhythm, doors/windows placed on the modelled walls (never the merged-footprint bbox), porches attached to and legible on the front wall where documented; no unevidenced chimneys/dormers.
3. Refinement: bands, porch columns/rails, chimneys/dormers/signage only as documented; lettering not modelled. Palette wall [0.55, 0.3, 0.22, 1], roof [0.58, 0.6, 0.62, 1], accent [0.16, 0.18, 0.2, 1], texture stone — from evidence, not generic tan.

Heights eave 6.2 m / total 9.2 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow documented rhythm. Mapillary not used.

5. Fix round (stage-5, awaiting re-judge): front sliding shop door enlarged to 5.2 m with track/centre seam and three upper casements enlarged to dominate the front gable; attached shed given door/window on its own walls. Merged/oversize footprint identity unchanged and still held — documented main block modelled within it, no footprint claim made.

## Judge reviews

# Judge — 00000103 (Yavapai, Arizona tranche az5-0, independent judge, not sculptor)

Scores: 3.5/3/3/4/2.5 = 3.20
Verdict: HELD
Largest discrepancy: oversize merged 593m2 footprint vs modelled main block; front sliding shop door and three large upper casements not legible
footprintProblem: merged

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

## Critique
Two-story barn massing, sandstone-over-metal banding and grey metal roof read correctly against Photos 1-2, and side openings are regular. Front gable elevation is weak: large sliding doors/upper window trio do not dominate as in photo, attached east shed is absorbed. Identity remains oversize/merged.

Evidence: nomination text/photos in cache-az5-0 (placeholder/not-digitized cases noted above), README evidence/match, candidate.gltf render via pipeline/render_gltf_png.py. Renderer ignores wall texture (tan default), so materials judged from sculpt palette/texture type, not render wall colour; painter's-algorithm triangle artefacts not scored as geometry.

## Regression / detail check
Window/opening regularity, silhouette details (chimneys, dormers, signage, finials/statue-vs-spire) checked against nomination/photos above; no complexity-without-evidence regression credited. Fix round should address largest discrepancy first, then re-judge.

## Re-judge after stage-5 fix (separate critical judge, not sculptor/fixer)

Final scores: 3.5/3.5/3.5/4/2.5 = 3.40
Verdict: HELD
Largest discrepancy: merged 593m2 oversize footprint identity; modelled main block's roof reads hip-like and front sliding door/upper casement trio still not dominant in render
footprintProblem: merged

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Candidate verified identical to rounds/stage-5.gltf and compared with rounds/stage-3.gltf renders (pipeline/render_gltf_png.py) against cached nomination Section 7 text/photos in cache-az5-0. Renderer is tan/texture-blind, so materials judged from README palette/texture; painter's-algorithm triangle artefacts not scored as geometry except where noted as overlapping bay geometry.

Critique / regression / detail check: Stage-5 enlarged front door/casements and shed openings vs stage-3, no window-irregularity regression; sandstone/metal banding and grey metal roof palette correct (renderer tan-blind). Silhouette: no unevidenced chimney/dormer/signage.
