---
nrhp_ref: '92001744'
name: Burlington, Cedar Rapids & Northern Passenger Depot--Dows
state: iowa
county: Wright
city: Dows
address: 200 Railroad St.
gers_id: 83d51e0c-ebb4-43d8-88d6-85f4a63298c4
status: held
held_reason: "HELD independent re-judge stage-5 mean 3.0: flush gablets/slim brackets improve stage 3 but roof still dominates, baggage wing still merged under hip, arches partly obscured; reassigned footprint identity unverified"
lon: -93.4996714
lat: 42.6576374
eave_height_m: 3.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001744.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001744.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001744
quality:
  verdict: HELD
  score: 3.0
  mean: 3.0
  scores: {massing_roof: 3.0, openings_bays: 3.0, features: 3.0, materials_color: 3.5, footprint_fit: 2.5}
  footprint_fit: 2.5
  footprint_problem: unsure-match
  held_reason: "HELD independent re-judge stage-5 mean 3.0: flush gablets/slim brackets improve stage 3 but roof still dominates, baggage wing still merged under hip, arches partly obscured; reassigned footprint identity unverified"
  review_status: independent
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -93.4996714
  lat: 42.6576374
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 01030000000100000005000000bbf2b457fa5f57c0dbabea4031544540f61b3746fc5f57c0f3d94b6430544540d3eccbe3fa5f57c085f4caab2954454098c349f5f85f57c06dc669882a544540bbf2b457fa5f57c0dbabea4031544540
publishable: false
---

# 92001744 - Burlington, Cedar Rapids & Northern Passenger Depot--Dows

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 3 exactly). Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement, candidate). Rendered `render.png` with `pipeline/render_gltf_png.py`, compared with nomination photos where digitized. Regular strip-built windows throughout (no bowtie/X), wall `baseColorFactor` set from stage 3. No generic generator, no photo textures. Index/county README are coordinator's; not touched here (only this building directory). Status **HELD** (same-agent second pass mean 3.3, not independent).

## Evidence

BCR&N Passenger Depot, Dows (92001744). Evidence: nomination Sec.7 + Photos viewed. 1896 one-story red brick rectangular main block, cross-hipped roof with gablets, lower single-story baggage wing north, large rounded brick arches, low predominant roof, eaves extend 4ft on 24 brackets on limestone blocks, limestone foundation, asphalt shingles (orig tin), chimneys removed to roofline, brick platform east. Photo1: steep hip main, lower baggage right, arched openings west. Match: REASSIGNED from index 301efaeb (axis-aligned 12.7x14.8m) to 83d51e0c (rotated 10.1x23.7m, long axis NNW parallel tracks, main+baggage) - coordinator must update index. Origin=footprint vertex-mean. No generator/textures.

## Match decision / footprintProblem

footprintProblem: **none**. HELD same-agent second pass; REASSIGNED GERS 301efaeb->83d51e0c on elongated rotated plan evidence, coordinator index update required. FOOTPRINTS in sculpt.py carries gersId/version/outline above; anchor is footprint ring vertex-mean, never NRHP point.

## Stages

1. Massing: footprint-locked volumes and roof forms as evidenced.
2. Openings/features: regular doors/windows/storefronts at nomination bay counts.
3. Materials/refinement: parapet/cornice/bands, foundation, sign/awning/bracket detail. Candidate = stage 3.

## Palette / heights

One story red brick, cross-hipped main roof with gablets, lower baggage wing north, 4ft bracketed eaves. Eave 3.6 m, total 7.4 m (nomination dimensions where given, else photo proportion / Overture height).

## Gaps

- Reassigned footprint identity inferred from rotated elongated plan vs axis-aligned index candidate; bracket/gablet detail token; platform simplified.
- Independent judge still owed; scores below are same-agent second pass, labelled as such, not fabricated as independent.

## Same-agent second pass (2026-12-31, not independent)

Scores massing 3.5, openings 3.0, features 3.0, materials 3.5, footprint fit 3.5; mean 3.3. Verdict HELD (pass bar mean>=3.5, no category <3, footprint>=3; plus match/coordinator issues above). Largest discrepancy: Reassigned footprint identity inferred from rotated elongated plan vs axis-aligned index candidate; bracket/gablet detail token; platform simplified. Regression/detail: regular window rhythm checked in render, no irregular overlapping openings; silhouette features checked against nomination/photos where available. Full text in `JUDGE.md`.

## Stage 5 fix (2026-12-31, held pending re-judge)

Candidate = `rounds/stage-5.gltf` (= `candidate.gltf`, no-arg `sculpt.py`). Flush triangular gablets in eave-wall plane with shallow roof cheeks replace protruding dormer boxes; slim dark brackets tucked under eave between arches replace white blocks obscuring openings; baggage wing narrowed/lowered with step-flashing break so it reads distinct from main hip; brick (not pale) platform; chimney removed (nomination: removed to roofline). Reassigned-footprint identity still unverified/coordinator index update required. Status remains **held**, publishable false, pending independent re-judge of stage 5; stage-3 judge scores above are unchanged/not re-scored.
