---
nrhp_ref: '82002507'
name: Vinther and Nelson Cabin
state: idaho
county: bonner
city: Coolin
address: Eight Mile Island
gers_id: 0d9e3343-0d31-44f5-a837-71955eef51e5
overture_version: 1
status: finished
held_reason: null
lon: -116.838455675
lat: 48.579606325
eave_height_m: 2.9
total_height_m: 5.25
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002507.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002507.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002507
sculpt: sculpt.py
anchor:
  lon: -116.838455675
  lat: 48.579606325
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a43e24d7a8355dc069d6636c324a484014ac167daa355dc0936fb6b9314a4840d3d62da7a9355dc0b8f5e4ab2e4a4840bc838e0ca8355dc053a005572f4a4840a43e24d7a8355dc069d6636c324a4840
  bbox:
  - -116.8385308
  - 48.5795493
  - -116.8383819
  - 48.5796638
footprint_problem: none
publishable: true
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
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

# 82002507 — Vinther and Nelson Cabin

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Vinther and Nelson Cabin, Eight Mile Island: one-story log cabin approx 25x29ft, sill logs on round cedar posts raising cabin, cedar logs hewn both sides, tenon/lap notch corners trimmed flush, chinked lower walls. Photo from east: low log cabin among trees, gable roof, multi-pane windows, door right, small porch/steps. Modelled at documented 8.8x7.6m; footprint 84.1m2 name-matched.

## Match decision

Top candidate score 48.3, dist 14.5m, name-sim 0.91 'Vinther Nelson Cabin', area 84.1m2. Rejected mainland cabins 254m+.
Match confidence: high (name match). Chosen GERS 0d9e3343-0d31-44f5-a837-71955eef51e5 v1, score 48.3, dist 14.5m, area 84.1m2, evidence ['dist 14.5m', "name-sim 0.91 'Vinther Nelson Cabin'"].
Anchor = footprint ring vertex-mean (-116.838455675, 48.579606325), never the NRHP point [-116.83852175799996, 48.57978172300005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 8.8x7.6 m model on footprint axes (u at 108.9°, centre offset -0.0,0.1 m from anchor; front facade -v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos; unseen faces kept plain/sparse, no invented regular grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 2.9 m / total 5.1 m from nomination form, documented dimensions and photo proportion.
Wall [0.42, 0.32, 0.24, 1], roof [0.36, 0.3, 0.26, 1], accent [0.55, 0.44, 0.34, 1], texture wood.
Gaps: interior/rear details from text only where photos do not show them. Mapillary not used — NPS/SHPO text+photos were sufficient.

## Stage 5 fix (independent-judge HELD)

Plain dark-glazing sash/picture/arch/disc openings via local helpers (no X/star muntins; outward from model centre, not merged centroid), wall baseColorFactor so brick/stone/log colour reads without texture. modest gable roof, log courses/corner notching, sill logs/cedar posts, multi-pane sash, door porch/steps, chimney seated. Stage-4 is the judge-gate copy of stage-3; stage-5 = candidate, verified no-arg run.

## Stage 6 fix (stage-5 rejudge HELD)

Roof mass reduced (lower ridge, narrower overhang) to low-cabin proportion, chimney reseated; hewn-log courses and multi-pane sash boldened. Plain sash/openings only (no X/star muntins), documented materials, floating elements seated, merged/complex models kept inset at documented scale, facade orientation as documented; FOOTPRINTS/anchor unchanged. Stage-6 = candidate, verified no-arg run; `rounds/stage-6.gltf` is the candidate copy.

## Judge reviews

# Judge review — 82002507 Vinther and Nelson Cabin

Independent judge, stage-3 model (`rounds/stage-3.gltf`) rendered in 4 rotations and compared with nomination Section 7 and cached photos. Scores are massing/openings/features/materials/footprint-fit, each /5. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3.

Scores: 3/2/3/3/4 = 3.0
Verdict: HELD
Largest discrepancy: Overscaled pyramidal-hip roof over sparse X windows; log walls read as beige siding with token log lines, multi-pane east windows and door/porch rhythm weak
footprintProblem: none

Raised sill logs on cedar posts, steps and cabin scale are present and footprint is name-matched at documented size, but hewn-log/chinked character and photo fenestration do not read.

Final scores: 3/3/3/4/4 = 3.4
Verdict: HELD
Largest discrepancy: Log courses/corner notching, multi-pane sash, door porch/steps and sill posts improved vs stage-3, but roof still overscaled pyramidal-hip mass over low cabin in photo
footprintProblem: none

Final scores: 3/3/4/4/4 = 3.6
Verdict: PASS
Largest discrepancy: Roof mass reduced and log courses/multi-pane sash/door steps boldened vs stage-5; remaining discrepancy is hip-like roof vs photo gable and sparse rear fenestration
footprintProblem: none
