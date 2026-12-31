---
nrhp_ref: '78001046'
name: Bagley, John A., House
state: idaho
county: bear-lake
city: Montpelier
address: 155 N. 5th St.
gers_id: c81c2c24-2987-4ace-b7b9-e764f5e1d7da
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.3011646375
lat: 42.32490275
eave_height_m: 8.6
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001046.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001046.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001046
sculpt: sculpt.py
anchor:
  lon: -111.3011646375
  lat: 42.32490275
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000017eafa4f48d35bc097ac8a70932945402a05381845d35bc03271506793294540e327c41245d35bc0eee5e37f972945406c0e6b8544d35bc0c466367e972945400def288444d35bc0f35a649698294540be761f3647d35bc02f17f19d9829454011757a3947d35bc05455682096294540f98b344c48d35bc0a753c3239629454017eafa4f48d35bc097ac8a7093294540
  bbox:
  - -111.3012886
  - 42.3248109
  - -111.3010569
  - 42.32497
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001046 — Bagley, John A., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Three-story Queen Anne clapboard/shingle house 1902, octagonal corner tower, pedimented porch hipped roof abbreviated gables, porch balustrade turned columns denticulated cornice faces south, east circular leaded window second-story oriel below gable, west two-story bowed bay leaded transoms below gable, bracketed rear porch. Photo front from southeast: octagonal tower left, south porch, gabled dormer, chimneys.

## Match decision

Chosen 248m2 L outline at 4.0m exceeds house-plus-porch extent; documented Queen Anne massing inset, remainder demoted to low plinth, so too-big. Chosen c81c2c24-2987-4ace-b7b9-e764f5e1d7da v2 score 36.0, dist 4.0 m,
area 247.9 m2. Anchor = footprint ring vertex-mean (-111.3011646, 42.3249027),
never the NRHP point (-111.30113486999994, 42.32500612700005).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 8.6 m / total 12.2 m from documented dimensions, documented wall
heights where given, and photo proportion. Wall [0.88, 0.85, 0.78, 1], roof [0.38, 0.34, 0.3, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: heights and some bay positions from photo proportion where text is silent;
unseen faces kept plain or at documented counts only.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 78001046

Scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: The documented front gable with oriel/circular window and the west bowed bay are missing, leaving a generic hip-roofed block with a striped tower.
footprintProblem: too-big

Nomination/photo: three-story Queen Anne, octagonal corner tower, pedimented south porch, front gable/oriel, east circular leaded window, west two-story bowed bay, chimneys. Model: tower, porch and chimneys present, but main roof is a plain hip, bays/oriel absent, tower texture reads as exaggerated horizontal stripes, and the L outline exceeds the house with a large demoted slab.

Method: Section 7 text and nomination photos from the cached tranche2-23/24 evidence were compared with z-buffered, texture-aware renders of candidate.gltf from both front corners, the rear, and aerial/plan, and with the glTF materials/bounding box directly. Categories are Massing/Openings/Features/Materials/Footprint-fit.

Fix round (stage-5, awaiting re-judge; scores/verdict above unchanged): large front cross-gable with oriel and circular leaded window added; west two-story bowed bay added; tower/bay smooth cream (striped texture removed); plinth muted/demoted. Saved as rounds/stage-5.gltf, candidate.gltf byte-identical, sculpt.py no-arg reproduction verified; render-verified front/ends/plan (z-buffered, texture-aware).

Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Tower and main block remain boxy with plain rectangular openings and sparse rear fenestration.
footprintProblem: none

Re-judge: front cross-gable with oriel/circular window, west bowed bay and smooth tower finish are visible; house is inset at documented scale with remainder demoted, lifting too-big to none/FP3, but massing/openings remain generic.
