---
nrhp_ref: '78001829'
name: Atchison, Topeka and Santa Fe Railway Depot
state: new-mexico
county: socorro
city: Magdalena
address: Off U.S. 60
gers_id: a28f22e4-e6fc-45f1-a09d-1c697dd10002
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.24342805
lat: 34.1182526
eave_height_m: 3.6
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001829.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001829.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001829
sculpt: sculpt.py
anchor:
  lon: -107.24342805
  lat: 34.1182526
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005650076891cf5ac057aab0be260f41409483d90498cf5ac00cc3ec0a220f41409586753e97cf5ac06700b90e1f0f41405753a3a190cf5ac0b2e77cc2230f41405650076891cf5ac057aab0be260f4140
  bbox:
  - -107.2436535
  - 34.1181353
  - -107.2432026
  - 34.1183699
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: c80f346c-8986-487f-ad87-e1f966cfc900
  judge_agent: 547c79f2-ccb1-4656-a9e3-9ce4c2df359e
  fix_agent: 95e9bc11-7277-4fc7-a1fa-13de9f8ee476
  rejudge_agent: f0c75052-9aca-49ba-9ed2-eee276d53940
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001829 — Atchison, Topeka and Santa Fe Railway Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Section 7 + photo looking southeast viewed. c.1915 long narrow one-story frame depot, pitched roof, Frame Depot No.3 with extra-large freight room, 125x25ft, concrete foundation, shiplap siding painted yellow, red asphalt roof sheeting, single corbeled brick chimney, brackets under gable ends, Santa Fe emblem/Magdalena letters east end, plank freight platform, projecting bay with small gable breaking roofline.

## Match decision

REASSIGNED to candidate 1 'Magdalena Village Hall' 444.8m2 40.9x12.9m: nomination says village bought depot for municipal offices/library; length fits 125ft. Top Market Place candidate rejected (Bank/Main St block). Score 4.9/dist35.1m, identity by use+size, flagged provisional.
Chosen GERS `a28f22e4-e6fc-45f1-a09d-1c697dd10002` v2, area 444.8 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-107.24342805, 34.11825260), never the NRHP point (-107.24387212499994, 34.117906928000025).

## Model / stages / palette / heights

1. Massing: footprint-rooted 40.5×11.0 m frame (u at -156.9°, front S), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: documented features (porch/veranda, parapet, towers, chimneys, dormers, signs as bands) and palette; lettering not modelled.

Heights eave 3.6 m / total 5.8 m from nomination form and photo proportion.
Gaps/inference: Footprint wider than 25ft (platform/additions); lettering not modelled. Unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos or labelled substitutes were sufficient.

## Stage 6 fix round (2026-12-30, second fix; HELD per stage-5 re-judge in JUDGE.md; no new scores)

Largest discrepancy addressed: Oversized footprint demoted at both ends: compact taller central depot (22m, ridge 6.2m, operator bay) with low trim freight-shed ends and a narrower platform, so the documented depot reads instead of one 40.5m slab; windows/freight doors enlarged.
Systemic material fix: wall texture set to plain stucco (no diamond-pattern brick/stone/clapboard texture) and wall colour carried as explicit glTF `baseColorFactor` (evidence WALL colour) via `write_model(stage=6, texture_from_stage=6, wall_color_from_stage=6)`; roof/trim/accent materials already carried baseColorFactor and were re-verified. Additions/secondary masses demoted in height/material where the judge found the complex or portion oversized. Regression check vs stage 5: openings kept regular, no irregular/overlapping openings added; FOOTPRINTS, anchor and GERS unchanged (shared-pair portions stay). `rounds/stage-6.gltf` = no-argument `candidate.gltf` (verified byte-identical). Verdict remains HELD pending independent re-judge; no new scores claimed here.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5 fix below awaits independent re-judge. No scores claimed in this README.

## Stage 5 fix

Projecting operator bay with its own small gable on the front wall, large freight doors and regular windows on the actual front plane, plank platform occupying the surplus footprint strip so the depot body reads at its documented narrow width, eave brackets both sides, and emblem disc plus station sign panel with letter ticks at the east gable end. Remaining: identity still provisional (village-hall reuse), footprint still wider than the 25 ft depot, lettering as ticks not text.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified and candidate identical to stage-5. FOOTPRINTS/anchor/GERS unchanged. Wall material carries explicit `baseColorFactor` in the documented wall colour over a near-white pattern texture, so texture-blind renderers show the evidence colour rather than default beige; all other materials carry explicit baseColorFactor. Held awaiting independent re-judge; no scores claimed.
