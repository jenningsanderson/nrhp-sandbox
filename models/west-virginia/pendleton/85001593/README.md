---
nrhp_ref: '85001593'
name: Bowers House
state: west-virginia
county: pendleton
city: Sugar Grove
address: Brandywine-Sugar Grove Rd.
gers_id: 9d550990-56fa-45db-9764-00cfb4f4605a
overture_version: 1
status: finished
held_reason: null
lon: -79.31001271666666
lat: 38.512162225000004
eave_height_m: 6.2
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001593.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001593.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001593
anchor:
  lon: -79.31001271666666
  lat: 38.512162225000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000026d6f37fd8d353c0d5a8d1f58e41434038899c19d8d353c0ff9d488b8e414340de6badd4d8d353c0c4b9e1d28c414340981ea8aed7d353c08f92b2a08b4143406281afe8d6d353c03bea43728d414340f7b64f7dd6d353c0e761b2028d414340c84c58d1d5d353c0b7d7dd978e4143407bdd2230d6d353c0bd6603fa8e414340a42ebe0dd6d353c022fe614b8f414340b6db2e34d7d353c0c265ba7c904143408685a460d7d353c0811a081390414340f76bfcd3d7d353c0a41efd8a9041434026d6f37fd8d353c0d5a8d1f58e414340
  bbox:
  - -79.3101093
  - 38.5120736
  - -79.3099254
  - 38.5122236
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001593 — Bowers House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).

## Evidence

Queen Anne house c.1900: two asymmetrical polygonal towers with shingled conical/pyramidal caps and finials, contrasting herringbone wood siding, projecting gables and bays, large brackets, German siding, stone/brick foundation, standing-seam metal roofs, enclosed side/rear porches, wraparound front porch. Photos: white siding, tall octagonal tower with bell-shaped cap left-centre, smaller conical tower right, bay windows, porch across front.


## Match decision

Dist 0.9 m score 39.1, 143.8 m2 irregular footprint with tower/bay projections; accepted.
Anchor = footprint ring vertex-mean (-79.31001271666666, 38.512162225000004),
never the NRHP point [-79.30997531299994, 38.51211112100003]. Footprint 143.8 m2,
dist 0.9 m, score 39.1, sources ['OpenStreetMap'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche flags for shared/wrong claims).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (siding), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 6.2 m, total 11.4 m from nomination
description + photo proportion; Overture height None not used as eave.

## Review

Pending independent judge; sculptor did not self-judge. Status held.

## Stage 5 fix (held, pending re-judge)
Implemented JUDGE.md fixes, largest first: tall tower pulled into the
front footprint corner (centre v 4.9->2.6) rising through the house
body, small tower into the rear-west corner; both given flared
bell/conical shingled caps with shingle banding and facet-aligned tower
windows (small tower no longer blank, no floating windows); porch
extended wraparound front + west return with columns/rails; glazed
projecting bay added; herringbone-contrast banded siding panels and
enclosed rear porch added; unevidenced chimney removed; foundation
slab shrunk to the traced outline. `rounds/stage-5.gltf` ==
`candidate.gltf`; `render.png` regenerated. Held pending re-judge; not
re-judged by fixer.

## Stage 6 fix (held, pending re-judge)
Tall tower rebuilt per photos: full-height shaft protruding at the front
corner with cornice ring, stepped flared shingled skirt at eave level,
glazed upper drum, and cap seated on the drum via an eave ring (no
floating mushroom flare); small tower given the same skirt/drum/seated
cap at smaller scale; drum windows added; blank south wall glazed.
`rounds/stage-6.gltf` == `candidate.gltf`; `render.png` regenerated.
Held pending re-judge; not re-judged by fixer.

## Judge reviews

# JUDGE — 85001593 Bowers House

Independent judge (did not sculpt). Evidence: Section 7/photos (Queen Anne c.1900, two asymmetrical polygonal towers with shingled conical caps/finials, herringbone + German siding, projecting gables/bays, large brackets, wraparound front porch, enclosed side/rear porches, standing-seam roofs); render and sculpt.py inspected (geometry not edited).

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.0 | Two towers and mixed gable/hip roofs present, but tall tower sits largely outside the main walls and reads as a detached water-tower; caps are plain cones, not bell/shingled forms in photos. |
| Openings/bays | 3.0 | Regular tall sash on main block, but small tower is blank, tall-tower windows are placed on a floating segment, and bay-window glazing is absent. |
| Features | 3.0 | Finials and front brackets present; wraparound porch reduced to a short front segment, herringbone siding and enclosed porches absent, chimney unevidenced in evidence summary. |
| Materials/color | 3.5 | White siding and grey standing-seam palette correct; tower shingles not distinguished. |
| Footprint fit | 3.5 | 143.8 m2 irregular OSM trace with projections at 0.9 m, score 39.1; rectangular foundation slab and tower placement spill beyond the traced outline. |

Final scores: 3.0/3.0/3.0/3.5/3.5 = 3.20
Verdict: HELD
Largest discrepancy: Tall tower integration: it stands apart from the house body with floating windows instead of rising through the front corner as photographed.

Specific fix instructions:
- Pull tall tower into the footprint corner, align its windows to its own facets, and give both towers shingled bell/conical caps with tower windows.
- Extend porch around the front/side as documented with columns/rail; add bay glazing and herringbone-contrast siding panels.
- Regression/detail: main bay rhythm regular; silhouette has both finials, but porch/tower detail is under-modelled rather than over-complicated.

footprintProblem: none

## Re-judge — stage 5 (independent, did not sculpt/fix)
Small tower is now glazed and integrated and the wraparound porch, glazed bay, herringbone panels and enclosed rear porch are present with no unevidenced chimney. However the tall tower shaft is largely hidden behind the main roof and its oversized flared cap still reads as a detached mushroom, and the central side wall remains blank; tower integration, the original largest defect, is only partly fixed.
Final scores: 3.0/3.5/3.5/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Tall tower still does not rise visibly through the front corner as photographed; its cap floats above the roof.
footprintProblem: none

## Re-judge — stage 6 (independent, did not sculpt/fix)
Both towers now read as seated, glazed drums with flared shingled skirts and caps on eave rings rather than floating mushrooms, the small tower is integrated at the corner, the formerly blank south wall is glazed, and the wraparound porch, glazed bay, herringbone panels and enclosed rear porch from stage 5 remain with no regression in sash rhythm. The tall tower shaft is still partly occluded by the main roof in this render angle and the roof planes are plainer than the photographed standing-seam/gabled complexity, so massing rises only to pass level, not above it.
Final scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Tall tower shaft remains partly hidden behind the main roof rather than protruding full-height at the front corner as photographed.
footprintProblem: none
