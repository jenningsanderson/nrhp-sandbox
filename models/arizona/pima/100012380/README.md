---
nrhp_ref: '100012380'
name: Joesler-Loerpabel House
state: arizona
county: pima
city: Tucson
address: 306 N Longfellow Avenue
gers_id: fe0caee8-5261-4ff8-a3f0-3ef0ce53d5c0
overture_version: 2
status: finished
held_reason: null
lon: -110.90711094
lat: 32.22551165
eave_height_m: 3.8
total_height_m: 5.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100012380.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100012380.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100012380
sculpt: sculpt.py
anchor:
  lon: -110.90711094
  lat: 32.22551165
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000013000000b87e55890dba5bc0b5b05d90e31c4040994b05700eba5bc08c31b08ee31c40407ced3e6c0eba5bc0656ebe11dd1c40404cf3d8e00eba5bc0d0aee710dd1c4040ecd396df0eba5bc0a82105aada1c40408190d1a60fba5bc06de179a9d81c4040db96b7d90eba5bc04a534ec5d71c404046088f360eba5bc0fc81bc68d91c4040e11170630eba5bc0f6d8f1bad91c4040f93c354d0eba5bc0cc8756ddd91c4040c39ca04d0eba5bc05af44e05dc1c40406b9f8ec70cba5bc0efb32506dc1c40406b9f8ec70cba5bc0d67f8c6fde1c4040b7c370bf0dba5bc0d67f8c6fde1c4040b7c370bf0dba5bc01122742bdf1c4040cf6163030eba5bc01122742bdf1c40409ac1ce030eba5bc0b11303c9e01c40408effa7870dba5bc046d3d9c9e01c4040b87e55890dba5bc0b5b05d90e31c4040
  bbox:
  - -110.9072053
  - 32.2253348
  - -110.90703
  - 32.2256947
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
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

# 100012380 — Joesler-Loerpabel House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: stage-5 fix awaiting independent re-judge (judge scores in JUDGE.md).

## Evidence

1936 Joesler own house, adobe masonry stucco, stepped stark-white facade with blue trim, J/crescent plan garage wing projecting southwest, open arcade at garden patio, International/Pueblo blend. NPS not digitized; City landmark nomination summary read.

## Match decision

Chosen GERS `fe0caee8-5261-4ff8-a3f0-3ef0ce53d5c0` v2, score 90.0, dist 0.0 m,
area 218.7 m², sources OpenStreetMap, evidence ['point-in-footprint', 'dist 0.0m'].
point-in-footprint score90 area219m2, margin over 67m2 neighbour; long N-S footprint fits J-plan.
Anchor = footprint ring vertex-mean (-110.90711094, 32.22551165), never the NRHP point
(-110.90709699999996, 32.22548000000006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 30×11 m modelled mass on footprint axes
   (u at 79.9°), roof/massing per evidence above; merged/terrace footprints shrunk
   to documented building dimensions where stated in match decision.
2. Openings/features: bay rhythm, doors and windows per Section 7/substitute evidence,
   on modelled walls only.
3. Refinement: parapet/cornice bands, vigas/porch columns, chimneys, towers,
   steps and defining features as documented; no unevidenced dormers/signage;
   flat roofs pale behind parapets, dark glass accent.

Heights eave 3.8 m / total 5.2 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
documented rhythm. Mapillary not used.

## Stage 5 fix round (az7-2)

5. Stage 5 fix: 30x11 slab replaced by 5-segment J/crescent arc (~190m2 in 219m2 footprint) with stepped heights, angled SW garage wing, curved open garden arcade; blue moved to trim bands/arcade (roof mat), glass dark. Regression vs stage 3: documented identity features and regular opening rhythm kept, no unevidenced dormers/signage added; complexity only where judge cited missing documented form. Palette wall [0.94, 0.92, 0.88, 1] roof [0.12, 0.28, 0.55, 1] accent(dark glass) [0.1, 0.14, 0.18, 1], texture stucco; flat roofs pale trim where applicable. Awaiting independent re-judge; held caveats above unchanged.

## Judge reviews

# Judge review — 100012380 Joesler-Loerpabel House

Separate critical judge (never sculptor), tranche az7-2. Evidence: Section 7 / substitute evidence in cache-az7-2 (text-led; NPS Photos PDFs in cache are placeholder/not-digitized for most refs), README palette/match, candidate.gltf render via pipeline/render_gltf_png.py. Materials judged from sculpt.py WALL/ROOF/ACCENT/TEXTURE palette and README, not render wash alone. Do not edit sculpt.py per judge brief.

Scores: 3/3/2/3/2 = 2.6
Verdict: HELD
Largest discrepancy: J/crescent plan flattened to a 30x11 m rectangular slab exceeding the 219 m2 point-in footprint; stepped facade and garden arcade only weakly legible
footprintProblem: too-big

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
White stucco and blue accent match documented stark-white/blue-trim palette, but accent renders as saturated blue window glass rather than trim. Varying slab heights hint at stepping and front columns hint at arcade; garage wing projecting southwest and J-plan curvature are not readable. Substitute city evidence only (NPS not digitized) caps confidence in bay rhythm.

## Regression / detail check
Window/opening regularity checked in render and sculpt.py bay lists: openings are regular/repeated, no irregular overlapping window regression; bowtie artifacts are renderer triangulation, not geometry. Silhouette details checked against evidence (chimneys, towers/crosses/weathervanes, dormers, porches/arcades, domes, signage): no unevidenced dormers/signage/statues added; documented silhouette items are noted above where present, simplified, or missing. Complexity without evidence is limited to generic bay rhythm on unseen elevations, flagged in critique.

## Re-judge after stage-5 fix (separate critical judge, never sculptor/fixer)

Evidence: Section 7 / substitute evidence in cache-az7-2 (NPS Photos PDFs placeholder/not-digitized for most refs; labelled honestly), README palette/match, candidate.gltf render via pipeline/render_gltf_png.py compared with rounds/stage-3.gltf (candidate verified identical to rounds/stage-5.gltf). Materials judged from sculpt.py palette/README, not render wash alone. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3. Identity caps applied honestly.

Final scores: 4/3/4/4/3 = 3.6
Verdict: PASS
Largest discrepancy: bay rhythm inferred from substitute city evidence only (NPS not digitized); segment roof caps read pyramidal in render triangulation
footprintProblem: none

### Critique
J/crescent plan now legible as five stepped arc segments (~190 m2 inside 219 m2 point-in footprint, score 90), angled SW garage wing and curved open garden arcade with blue-trim columns/beam. Stark-white stucco [0.94,0.92,0.88] with blue [0.12,0.28,0.55] moved to trim/arcade and dark glass, matching documented palette. Openings regular but unverified in detail, hence 3.

### Regression / detail check
Vs stage-3: 30x11 m slab replaced by documented J-plan, arcade and garage - improvement, no complexity without evidence. Windows regular/repeated, no overlap regression. No unevidenced dormers/signage/chimney; stepped facade and arcade silhouette now present.
