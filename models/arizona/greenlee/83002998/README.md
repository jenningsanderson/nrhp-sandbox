---
nrhp_ref: '83002998'
name: Billingsley, Benjamin F., House
state: arizona
county: greenlee
city: Duncan
address: 202 Main St.
gers_id: 990b5cf7-865b-433b-8f35-9e3592e7971f
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -109.10580093
lat: 32.72123639
eave_height_m: 3.5
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002998.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002998.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002998
sculpt: sculpt.py
anchor:
  lon: -109.10580093
  lat: 32.72123639
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000001bad4adc3465bc08219f8f6535c40403cfdfbe7c4465bc039ebf8d4565c4040292a768fc7465bc07685e39e535c40402370da42c6465bc0ef096d94505c4040b8a2de9dc6465bc03041b225505c4040363a8ceec5465bc0e44d7e8b4e5c40404e092d90c5465bc0f51494fd4e5c4040e29af16cc5465bc0fbbd5eab4e5c4040908bc5cac3465bc024c10aa6505c4040123933b0c4465bc0a6f512be525c404001bad4adc3465bc08219f8f6535c4040
  bbox:
  - -109.1059302
  - 32.721147
  - -109.1056933
  - 32.7213999
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 2f7fa391-ab15-431a-bc75-2260fba9de14
  judge_agent: 2fbceb75-052c-4080-ac0a-11f4cd2650c8
  fix_agent: 37bbdf27-c7c8-42b9-a64e-8d93eda2f7b0
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002998 — Billingsley, Benjamin F., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: judge HELD at stage-3; stage-5 fix applied, awaiting independent re-judge.

## Evidence

One-story slightly asymmetrical Queen Anne house, about 30x35 ft, steeply pitched truncated hip roof with wrought-iron cresting, stuccoed walls, two-bay recessed porch on southeast facade with turned posts/spindle screen, main entrance with screen door + coloured Queen Anne lights, canted three-sided frontispiece opposite porch, corbelled brick chimney, small hip-roofed ell at southwest, enclosed shed porch north (c.1940). Photo viewed.

## Match decision

Chosen GERS `990b5cf7-865b-433b-8f35-9e3592e7971f` v2, score 90.0, dist 0.0 m,
area 340.4 m², sources OpenStreetMap, Microsoft ML Buildings. score 90.0 point-in-footprint, dist 0.0 m, area 340.4 m2, margin 70.1; footprint far larger than documented ~98 m2 plan (merged porch/ell/vegetation?), model built to documented size offset toward footprint centre-east. Identity high, footprint too-big.
Anchor = footprint ring vertex-mean (-109.10580093, 32.72123639), never the NRHP point
(-109.10583326999995, 32.72125118800005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.7×9.1 m block on footprint axes (u at 35.5°,
   centre offset 2.0,2.0 m), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/parapets, chimneys, porch/belfry/vigas/steps as documented;
   lettering/signage text not modelled.

5. Stage-5 fix (judge HELD 3.20): projecting slab porch replaced with two-bay recessed porch in the facade plane (dark recess, turned posts, spindle screen flush with wall); plain-box frontispiece replaced with canted three-sided bay with windows on all three faces. Footprint remains too-big (340 m2 vs documented ~98 m2 plan); placement within it still unverified -- model kept at documented 30x35 ft size. Awaiting re-judge.

Heights eave 3.5 m / total 6.9 m from nomination form, documented
dimensions and photo proportion. Wall [0.88, 0.85, 0.79, 1], roof [0.38, 0.34, 0.32, 1], accent [0.28, 0.24, 0.22, 1],
texture stucco. Gaps/inference are flagged in held_reason and match decision
above; unseen elevations follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 83002998 Billingsley, Benjamin F., House

Independent judge (did not sculpt this model). Compared candidate.gltf render and sculpt.py against nomination Section 7 text and Photos PDF images in cache-az1-0, plus README match decision. Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 4/3/3/4/2 = 3.20
Verdict: HELD
Largest discrepancy: Footprint (340 m2) is far larger than the documented ~30x35 ft plan, so model placement within it is unverified; recessed porch is modelled as a projecting slab porch
footprintProblem: too-big

Steeply pitched truncated-hip massing, cresting, stucco walls, corbelled chimney, southwest ell, porch and frontispiece are all present, though the canted three-sided frontispiece is a plain box and turned posts/spindle screen are simplified to columns/band. Window rhythm is regular. Point-in-footprint identity is high but footprint fit fails the bar.

Regression/detail check: window regularity, silhouette details (belfry/spire, signage lettering not modelled, chimneys, dormers, cresting/vigas as applicable) checked against NPS text/photos above; complexity without evidence is flagged where present.

## Re-judge — stage-5 (independent)

Independent re-judge (did not sculpt/fix this model). Compared stage-5/candidate render vs stage-3 render, README stage-5 note, and cache-az1-0 nomination text/photos. Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 4/3/4/4/2 = 3.40
Verdict: HELD
Largest discrepancy: Footprint 340.4 m2 is far larger than documented ~30x35 ft (~98 m2) plan, so placement within it is unverified; recessed porch reads as an oversized dark void under the dominant hip roof
footprintProblem: too-big

Stage-5 improves identity: projecting slab porch replaced by two-bay recessed porch in facade plane with posts/spindle screen, and plain-box frontispiece replaced by canted three-sided bay with windows on all faces; truncated hip, cresting, chimney, stucco retained per Section 7/photo. Regression/detail: porch recess too dark/deep and roof overhang dominates, but no unsupported ornament added; cresting/chimney silhouette correct.
