---
nrhp_ref: '82001641'
name: Kent, Jerry, House
state: arizona
county: yuma
city: Yuma
address: 450 3rd Ave.
gers_id: be345338-a75d-4a4c-babe-e16c474893e8
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.62364074
lat: 32.71877295
eave_height_m: 6.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001641.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001641.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001641
sculpt: sculpt.py
anchor:
  lon: -114.62364074
  lat: 32.71877295
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000008f667627e9a75cc052b06b20025c40404c3d66fbeba75cc09a76d613025c4040cfbf5df6eba75cc0ad9113dcfe5b40407d57a945e9a75cc0d10bd2e7fe5b4040a6d65647e9a75cc024a8d02f005c404065187783e8a75cc077a62b33005c40402457fb85e8a75cc09415c3d5015c4040c4060b27e9a75cc0d5d63ed3015c40408f667627e9a75cc052b06b20025c4040
  bbox:
  - -114.6237782
  - 32.7187152
  - -114.6235665
  - 32.7188149
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001641 — Kent, Jerry, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied; awaiting re-judge. Judge scores in JUDGE.md are the stage-3 verdict; no new scores claimed.

## Evidence (inventory sheet read; Photos PDF viewed, 1 B/W photo, front facade from east)

1905 two-story frame house, asymmetrical massing irregular plan about 35 ft wide x 40 ft deep, horizontal board exterior, ridged roof cross gables north and south, attic vented through several gable dormers, discrete multi-paned double-hung windows, two-story porch fills southeastern quadrant, square undecorated columns. Colours are inferred from documented materials (photo is
black-and-white); unseen elevations follow the documented rhythm.

## Match decision

Chosen GERS `be345338-a75d-4a4c-babe-e16c474893e8` v2, score 24.9, dist 15.1 m,
area 192.0 m², sources OpenStreetMap, Microsoft ML Buildings.
Nearest candidate 15.1 m, score 24.9, area 192 m2, footprint 19.8x11.0 m vs documented 12.2x10.7 m: depth oversize incl. porch/rear, width convergence good, west side of 3rd Ave front east; rival 237 m2 at 17.3 m. Assumptive nearest, identity held. Margin vs next candidate score: 2.2.
Anchor = footprint ring vertex-mean (-114.62364074, 32.71877295), never the NRHP point
(-114.62340501699998, 32.71875034400006).

## Model / stages / palette / heights

1. Massing: modelled walls u -9.0..3.0 m (east), v -6.4..4.6 m (north) about the
   anchor, front east; two-story clapboard block subset, cross gables N/S, gable dormers, two-story SE porch.
2. Openings/features: doors/windows/vents on the modelled walls per evidence above.
3. Refinement: porch/columns, bands/cornices, dormers, chimneys, steps as documented;
   lettering/signage text not modelled.

5. Fix round (stage-5): two-story SE porch columns made square as documented, additional gable dormers added (several documented), south lower windows added west of the porch, unevidenced chimney removed. Assumptive match remains held. Large wall/roof planes panelized (<=2.4 m) and wall colour written as baseColorFactor so openings/features are not twisted/hidden in renders. Regression check vs stage-3: no added complexity without evidence; openings on modelled walls, not the footprint bbox.

Heights eave 6.4 m / total 8.6 m: Two story + cross-gable roof from sheet/photo; Overture height 5.5 m below eave estimate.
Palette WALL [0.87, 0.83, 0.75, 1], ROOF [0.43, 0.39, 0.36, 1], ACCENT [0.27, 0.29, 0.31, 1], texture clapboard,
from documented materials. Gaps/inference flagged in held_reason and match
decision. Mapillary not used — NPS sheet/photo were the evidence base.

## Judge reviews

# Judge — 82001641 (independent, az2-2 Yuma)

Scores: 3/2/3/3/2 = 2.6
Verdict: HELD
Largest discrepancy: Assumptive nearest footprint depth is oversize (19.8 m vs about 40 ft deep), stretching the irregular two-story plan.
footprintProblem: too-big

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Evidence: nomination Section 7 text and B/W photo from cache-az2-2 (82001641-Text.txt / img/82001641-1.png), README match/model notes, and independent render of candidate.gltf (cache-az2-2/render-judge/82001641.png). Colours judged only as documented-material inference because photos are black-and-white.

Critique: Two-story SE porch with square columns is the strongest feature and clapboard palette fits, but cross gables are messy, several gable dormers are missing, multi-paned double-hung windows are sparse/twisted. Detail check: dormer vents and window regularity, no invented ornament.

## Re-judge (stage-5, independent)

Final scores: 3/2/3/3/2 = 2.6
Verdict: HELD
Largest discrepancy: Assumptive nearest footprint depth is oversize (19.8 m vs about 40 ft deep), stretching the irregular two-story plan.
footprintProblem: too-big

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.
Evidence: nomination text and B/W photo from cache-az2-2 (82001641-Text.txt / img/82001641-1.png), prior JUDGE.md, README match/stage-5 notes, and independent renders of candidate.gltf (= rounds/stage-5.gltf, verified identical) and rounds/stage-3.gltf via pipeline/render_gltf_png.py. Colours judged only as documented-material inference because photos are black-and-white. This judge did not sculpt or fix this model.
Critique: Two-story SE porch with square undecorated columns remains the strongest feature, cross gables and additional gable dormers are present, and horizontal-board palette fits. Roof planes are fragmented/messy, multi-paned double-hung windows are sparse bowties, and dormer vents are tiny.
Regression check: Unevidenced chimney removed; square columns/several dormers are documented corrections, no invented ornament. Panelization triangulation regresses roof/opening cleanliness vs stage-3.
