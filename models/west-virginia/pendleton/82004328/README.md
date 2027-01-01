---
nrhp_ref: '82004328'
name: McCoy House
state: west-virginia
county: pendleton
city: Franklin
address: Main St.
gers_id: daa570b5-660d-4ce9-91d9-5bd97e11b384
overture_version: 2
status: finished
held_reason: null
lon: -79.33100746666666
lat: 38.64157125
eave_height_m: 7.6
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004328.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004328.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004328
anchor:
  lon: -79.33100746666666
  lat: 38.64157125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000179925a630d553c00cc3ec0a2252434082d6b26b31d553c086f1892b1d5243404e8a45c22dd553c05da626c11b524340248161542dd553c0560b91781e5243401de967452fd553c0796baa381f524340dcb4beed2ed553c09c97796121524340179925a630d553c00cc3ec0a22524340
  bbox:
  - -79.3311414
  - 38.641472
  - -79.3308917
  - 38.6416639
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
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

# 82004328 — McCoy House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).

## Evidence

Greek Revival brick house 1848, L-shaped, west facade two stories east three on slope, American-bond brick painted gray, sandstone ground level, off-centre gable perpendicular to west facade, standing-seam tin, dentils, one-bay portico with double Ionic columns, entablature, dentil band and balustrade, pilastered entrance with transom/sidelights, three-story NE porch, narrow 4/4 sash with green shutters, paired windows under architrave cornices, large centre second-floor window, inside end chimneys. Photos: gray brick 3-bay front, columned portico, low hip/gable roof, end chimneys.


## Match decision

Name-sim 1.00 point-in-footprint score 115, 259.4 m2 L footprint; accepted. Servants quarters separate, not modelled.
Anchor = footprint ring vertex-mean (-79.33100746666666, 38.64157125),
never the NRHP point [-79.33095378499996, 38.64154008300005]. Footprint 259.4 m2,
dist 0.0 m, score 115.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name McCoy House. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche flags for shared/wrong claims).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 7.6 m, total 9.6 m from nomination
description + photo proportion; Overture height 6.012836933135986 not used as eave.

## Review

Pending independent judge; sculptor did not self-judge. Status held.

## Stage 5 fix (held, pending re-judge)
Implemented JUDGE.md fixes, largest first: documented three-story NE
porch added stacked in the L notch (decks, columns, rails, roof);
front sash rebuilt as paired narrow 0.62 m lights with green shutters
(shutters also on side elevations); wall colour shifted tan-brown ->
painted grey; sandstone ground level banded distinctly with stepped
terraces on the low side for the slope; dentil banding under cornices
and portico entablature; pilastered entrance surround with transom.
`rounds/stage-5.gltf` == `candidate.gltf`; `render.png` regenerated.
Held pending re-judge; not re-judged by fixer.

## Judge reviews

# JUDGE — 82004328 McCoy House

Independent judge (did not sculpt). Evidence: Section 7/photos (1848 Greek Revival L-plan painted-grey American-bond brick, sandstone ground level, off-centre gable, dentils, one-bay double-Ionic portico with balustrade, three-story NE porch, narrow 4/4 sash with green shutters, paired windows, inside end chimneys); render and sculpt.py inspected (geometry not edited).

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.5 | L-plan with hip main roof and perpendicular gable wing reads well; slope-driven two/three-story change is not modelled. |
| Openings/bays | 3.5 | Three-bay front with centre door and large centre upper window correct, but 1.5 m paired units read as single wide slots and green shutters are absent. |
| Features | 3.0 | Portico columns, entablature, balustrade rail and chimneys present; documented three-story NE porch, dentil detail and pilastered entrance surround missing/token. |
| Materials/color | 3.0 | Roof grey is right, but walls render tan-brown against documented painted-grey brick; sandstone base barely distinct. |
| Footprint fit | 4.0 | Name-similarity 1.00, point-in-footprint, score 115, 259.4 m2 L footprint converges with plan. |

Final scores: 3.5/3.5/3.0/3.0/4.0 = 3.40
Verdict: HELD
Largest discrepancy: Missing three-story NE porch and painted-grey/shutter identity make the side elevations generic brick blocks.

Specific fix instructions:
- Add the three-story NE porch; narrow/paired-mullion the sash and add green shutters.
- Shift wall colour to painted grey, distinguish sandstone ground level, and add dentil banding.
- Regression/detail: bay rhythm regular and chimneys at ends; no signage/ornament invented, portico silhouette correct.

footprintProblem: none

## Re-judge — stage 5 (independent, did not sculpt/fix)
Three-story NE porch now stacks in the L notch, sash are paired/narrow with green shutters, walls are painted grey with a distinct sandstone ground level, and dentils and pilastered entrance surround are present; L-plan, portico and end chimneys show no regression. Grey is slightly dark and uniform but within the documented painted-brick read.
Final scores: 3.5/3.5/3.5/3.5/4.0 = 3.60
Verdict: PASS
Largest discrepancy: Wall grey renders darker/flatter than the painted-grey brick in the photos.
footprintProblem: none
