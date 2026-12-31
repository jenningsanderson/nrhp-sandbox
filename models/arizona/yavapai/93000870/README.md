---
nrhp_ref: '93000870'
name: Dunning, Charles H., Log Cabin
state: arizona
county: yavapai
city: Prescott
address: 811 Boulder Dr.
gers_id: 798eaaab-7ae0-4ce2-9411-cc21ed0f5589
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.4837535
lat: 34.5277655
eave_height_m: 2.8
total_height_m: 5.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000870.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000870.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000870
sculpt: sculpt.py
anchor:
  lon: -112.4837535
  lat: 34.5277655
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009ab51490f61e5cc0488ac8b08a43414011346612f51e5cc0488ac8b08a43414011346612f51e5cc0bcea01f3904341409ab51490f61e5cc0bcea01f3904341409ab51490f61e5cc0488ac8b08a434140
  bbox:
  - -112.483799
  - 34.52767
  - -112.483708
  - 34.527861
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000870 — Dunning, Charles H., Log Cabin

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate).
Status held: awaiting re-judge after stage-5 fix (stage-3 judge scores in JUDGE.md).

## Evidence (Section 7 read; Photos PDF viewed)

1932 Dunning Log Cabin: single-level chinked-log (dark honey/charcoal ponderosa), 850 sq ft basically L-shaped plan with small projecting room, high-pitch gabled roof, three shake-clad gables, prominent granite rock fireplace chimney, multi-pane windows in 2x6 frames, 9-pane front door. Photo p.1 viewed: massive stone chimney, log walls.

## Match decision

Chosen GERS `798eaaab-7ae0-4ce2-9411-cc21ed0f5589` v2, score 37.9, dist 2.1 m,
area 176.2 m², sources OpenStreetMap, Microsoft ML Buildings. score 37.9, 2.1m, 176m2 rectangle larger than 850sqft plan (terrace/deck merged); L sub-blocks modelled inside outline.
Margin vs next listed candidate score: 9.5. Anchor = footprint ring
vertex-mean (-112.4837535, 34.5277655), never the NRHP point [-112.48368499499998, 34.52776765800007].
Identity flag (stage 3): footprint too big/merged with terrace.

## Model / stages / palette / heights

1. Massing: footprint-rooted sub-block(s) on footprint axes (u at 90°),
   roof form per nomination; cross-gable/porch volumes kept as separate
   intersecting/attached volumes where documented, not collapsed to bbox.
2. Openings/features: bay rhythm, doors and windows on modelled walls only.
3. Refinement: parapets/bands, porches attached and legible, chimneys/dormers
   only where evidenced, signage band where documented (lettering not modelled).

5. Fix (judge 3.20 HELD, largest: sprawl over 176 m2 merged footprint vs 850 sq ft cabin): shrunk to ~71 m2 L cabin (main 9x5.6 m + wing + small projecting room, 13.6x6.7 m overall) centred in footprint; unevidenced screened porch removed; log walls now clapboard-textured horizontal log courses in dark honey/charcoal with corner log-end stacks, shake-clad gables and coursed granite chimney/foundation in grey palette (chimney no longer wall-coloured). Caveat: footprint remains too-big/terrace-merged; cabin position within it inferred.

Heights eave 2.8 m / total 5.5 m from nomination
stories/dimensions and photo proportion. Palette wall [0.4, 0.26, 0.15, 1], roof
[0.42, 0.4, 0.38, 1] (shake/granite grey), accent [0.18, 0.14, 0.1, 1], texture clapboard (log courses) — from documented
materials, not generic tan. Gaps/inference flagged in held_reason and match
decision; unseen elevations follow documented rhythm. Mapillary not used —
NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 93000870

Scores: 3.5/3.5/3.5/3/2.5 = 3.20
Verdict: HELD
Largest discrepancy: model sprawls across the 176 m2 terrace/deck-merged footprint, far larger than the documented 850 sq ft L-shaped cabin
footprintProblem: too-big

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Judge did not sculpt this building. Evidence: nomination Text Section 7 / README evidence summary and Photos PDF page image from cache-az5-3, compared with a fresh render of candidate.gltf (pipeline/render_gltf_png.py) and the sculpt geometry/opening placement. Front elevations on the far side of the isometric render were verified from geometry, not penalised for viewpoint.

Critique: Three shake-gabled volumes, high-pitch roofs, prominent central chimney and regular multi-pane-type openings are legible. However log walls use shingle-wall texture/dark brown only, granite chimney is wall-coloured rather than rock, and screened porch is not clearly evidenced in the summary.

Regression/detail check: Gables/chimney silhouette is evidence-based and windows regular; scale inflation and porch addition are the regressions, not window complexity.

## Re-judge after stage-5 fix (separate critical judge, not sculptor/fixer)

Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: 176 m2 terrace/deck-merged footprint is too big for the 850 sq ft cabin and cabin position within it is inferred; granite chimney still underscaled vs photo
footprintProblem: too-big

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, none<3, footprint>=3.
Evidence: nomination Section 7/physical description and Photos PDF image from cache-az5-2/cache-az5-3, README match/palette/stage-5 note, fresh renders of candidate.gltf (= rounds/stage-5.gltf by hash) and rounds/stage-3.gltf for regression comparison. Renderer is tan/texture-blind; materials judged from README palette/texture.

Critique: Shrunk to ~71 m2 L cabin centred in footprint, unevidenced screened porch removed, log-course walls in dark honey/charcoal with corner log-end stacks, shake gables and coursed granite chimney/foundation in grey palette match Section 7/photo in kind. Multi-pane openings regular. Materials from README (render tan/texture-blind).

Regression/detail check: Improvement over stage-3 sprawl/porch addition; gables/chimney silhouette evidence-based, windows regular. Chimney mass is the silhouette detail still weak; footprint caps score.
