---
nrhp_ref: '83002391'
name: Silva, Manuel, Barn
state: idaho
county: lincoln
city: Shoshone
address: E of Shoshone
gers_id: c8e4c52a-8e5d-4cb7-a9e5-7ce52a76df96
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.360612
lat: 42.92597575
eave_height_m: 2.8
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002391.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002391.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002391
sculpt: sculpt.py
anchor:
  lon: -114.360612
  lat: 42.92597575
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000732f302b14975cc0c8957a168476454020ef552b13975cc0a323b9fc877645405516855d14975cc0eacf7ea488764540a8565f5d15975cc0e0bda3c684764540732f302b14975cc0c8957a1684764540
  bbox:
  - -114.360679
  - 42.925906
  - -114.360545
  - 42.926045
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002391 — Silva, Manuel, Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint/massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials candidate = candidate). No stage-4: judge gate scores stage 3.
Status held: awaiting independent judge. No judge scores claimed.
Identity confidence: medium-high (2.5m, size ratio).

## Evidence (Section 7 read; Photos PDF viewed)

Barn approx. 16 by 30 feet, shingled half-gambrel roof, frame wall above east stone wall, vertical-board frame gables above one-story stone walls, openings in south gable, three randomly placed square windows in left wall, double-door-width opening offset left of facade. Photo shows long stone side wall, half-gambrel roof and boarded square windows.

## Match decision

Nearest candidate 2.5m away, 14.1x6.4m/89m2 vs documented 9.1x4.9m/44m2: same elongated ratio but overscaled, so documented block inset at anchor; too-big.
Candidate c8e4c52a-8e5d-4cb7-a9e5-7ce52a76df96 v1, score 37.5, dist 2.5m, area 89.2m2, evidence ['dist 2.5m'].
Anchor = footprint ring vertex-mean (-114.360612, 42.92597575), never the NRHP point [-114.36052227999994, 42.92604030200005].

## Model / stages / palette / heights

1. Massing: documented-form block 9.1x4.9m in footprint frame (u at 69.3°), offset (0,0) from anchor; roof form per nomination.
2. Openings/features: doors/plain sash per Section 7/photos; no invented regular grids on unseen faces beyond documented counts.
3. Materials: wall [0.21, 0.19, 0.17, 1], roof [0.4, 0.37, 0.33, 1], dark glazing accent [0.10, 0.14, 0.18, 1], texture stone; eave 2.8m / total 5.2m from nomination stories/dimensions and photo proportion.

Gaps: Half-gambrel approximated with gable plus eave flare; random window placement approximated from photo. Mapillary not used — NPS text/photos were sufficient.

## Fix round (stage 5)

Judge (stage 3): Scores: 2.5/3/2.5/3/2.5 = 2.7; Verdict: HELD; Largest discrepancy: Half-gambrel roof absent; plain gable with cream gable ends dominates the stone barn.; footprintProblem: too-big

Fix: Plain gable with cream ends replaced with half-gambrel profile, gable ends in wall tone; stone wall lightened; eave band darkened; low stone extension shrunk. Rendered 4 azimuths and compared with stage 3 (regression/detail pass: plain flat/segmental sash only, no X/star/pointed-arch panes; dark glazing accent [0.10,0.14,0.18]; wall colour via baseColorFactor, write_model stage=5). `rounds/stage-5.gltf` saved; `sculpt.py` builds it as `candidate.gltf` with no arguments, FOOTPRINTS embedded.

Remaining: Footprint overscaled vs documented 16x30ft (too-big cap). Ship everything; held status retained pending independent re-judge, no new scores claimed.

## Judge reviews

Scores: 2.5/3/2.5/3/2.5 = 2.7
Verdict: HELD
Largest discrepancy: Half-gambrel roof absent; plain gable with cream gable ends dominates the stone barn.
footprintProblem: too-big

Final scores: 3/3/2.5/3/2.5 = 2.8
Verdict: HELD
Largest discrepancy: Footprint overscaled vs documented 16x30ft; half-gambrel roof dominates and frame gable ends are blank wall-tone.
footprintProblem: too-big
