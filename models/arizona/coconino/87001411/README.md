---
nrhp_ref: '87001411'
name: Grand Canyon Power House
state: arizona
county: coconino
city: Grand Canyon National Park
address: Off West Rim Dr.
gers_id: c3159937-5a1b-493a-814b-b90cafb2ed94
overture_version: 2
status: finished
held_reason: null
lon: -112.1407092
lat: 36.05570832
eave_height_m: 8.6
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001411.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001411.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001411
sculpt: sculpt.py
anchor:
  lon: -112.1407092
  lat: 36.05570832
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000de59f74fd085cc0a61f1ed324074240c21ac28c04095cc0e6087481260742407a3ab24d05095cc0fd7d10131e074240c5049035fe085cc0515491651c0742400de59f74fd085cc0a61f1ed324074240
  bbox:
  - -112.1409487
  - 36.0555541
  - -112.1404697
  - 36.0558626
publishable: true
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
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

# 87001411 — Grand Canyon Power House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate).
Status held: stage-5 fix candidate awaiting independent re-judge (see JUDGE.md for stage-3 scores/verdict).

## Evidence (text+photos)

Section 7 + photo viewed: Grand Canyon Power House, large reinforced-concrete, native stone veneer lower two-thirds, exposed-aggregate concrete upper third, decorative wood cornice + balcony wrapping 3+ sides on cantilevered stones, jigsawn railing, Swiss-Chalet gently sloped gable roofs rolled composition, smaller west wing no balcony, multi-story steel-sash windows concrete lintels/spandrels, quoins.

## Match decision

Chosen GERS `c3159937-5a1b-493a-814b-b90cafb2ed94` v2, score 90.0, dist 0.0 m,
area 1131.6 m², sources OpenStreetMap, Microsoft ML Buildings, candidate name None.
Point-in-footprint score 90, area 1131.6 m2 rectangle 39.4x28.7 m.
Identity: identity confident; west wing merged in rectangle, modelled as end bay.
Anchor = footprint ring vertex-mean (-112.14070920, 36.05570832), never the NRHP point
(-112.14069437999996, 36.05566467500006).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 171.72°,
   u -19.7..19.7 m, v -14.4..14.4 m), roof form per evidence;
   cross-gables kept as intersecting legs where documented.
2. Openings/features: bay rhythm, doors/windows on modelled walls (never bbox),
   porches attached to modelled walls and legible.
3. Refinement: bands/cornices, chimneys/dormers only where evidenced, signage
   bands (lettering not modelled), steps/rails/piers as documented.
5. Fix round (judge largest discrepancy): smaller west wing split as distinct narrower/lower volume with its own cornice and NO balcony (nomination denies it); balcony now wraps main front+east end only; sash rhythm regular vs stage-3.
   Regression vs stage-3 render-checked; no irregular/overlapping openings added.

Palette wall [0.42, 0.36, 0.3, 1] / roof [0.28, 0.26, 0.24, 1] / accent [0.3, 0.2, 0.13, 1], texture stone —
from evidence materials, not generic tan. Heights eave 8.6 m / total
11.0 m. Eave 8.6/total 11.0 m from multi-story form+photo; Overture 7.53 m below eave, rejected.
Gaps/inference flagged in held_reason and match decision; unseen elevations
follow documented rhythm. Mapillary not used — NPS evidence as labelled above.

## Judge reviews

# Judge review - 87001411 Grand Canyon Power House

Separate critical judge (not the sculptor), tranche az6-2. Compared candidate.gltf render and sculpt geometry against nomination Section 7 / inventory form and photos in cache-az6-2; renderer is tan/texture-blind, so materials scored from README palette/texture. Identity caps applied honestly per README identity_held flags.

Scores: 3.5/3.5/4/3/3 = 3.40
Verdict: HELD
Largest discrepancy: smaller west wing is merged into one undifferentiated rectangle and given the balcony treatment the nomination explicitly denies it
footprintProblem: merged

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

Section 7 + photos: reinforced concrete with native stone veneer lower two-thirds, exposed-aggregate upper third, decorative wood cornice and balcony on cantilevered stones, jigsawn railing, gently sloped Swiss-Chalet gable roofs, smaller west wing with cornice but no balcony, multi-story steel sash, quoins. Balcony wrap, rails, cantilever stones, cornice and tall sash are strong; but one rectangle/one roof erases the wing, upper-wall trim material does not clearly read as exposed aggregate, and the upper window row/central door are inferred.

Regression/detail: sash rhythm regular, balcony/cornice silhouette correct; no chimney/dormer invention. Wing distinction is the fix, not more detail.

## Re-judge after stage-5 fix - 87001411

Separate critical re-judge (not the sculptor/fixer), tranche az6-2. Rendered candidate.gltf (byte-identical to rounds/stage-5.gltf) and rounds/stage-3.gltf, compared against nomination Section 7 / inventory form and photos in cache-az6-2; renderer is tan/texture-blind, so materials scored from README palette/texture. Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Identity caps applied honestly per README identity_held flags.

Final scores: 4/3.5/4/3.5/3.5 = 3.70
Verdict: PASS
Largest discrepancy: smaller west wing split is inferred within the merged rectangle, and the upper window row/central door remain inferred
footprintProblem: merged

Stage-5 splits the smaller west wing as a distinct narrower/lower volume with its own decorative wood cornice and no balcony, exactly as Section 7 requires, while the balcony with jigsawn railing on cantilevered stones now wraps only the main front/east end. Native stone veneer lower two-thirds vs paler exposed-aggregate upper third, quoins, multi-story steel sash and gently sloped Swiss-Chalet gables all read against the northeast-corner photo. Identity is confident (point-in-footprint, score 90).

Regression/detail: sash rhythm regular vs stage-3, balcony/cornice silhouette improved without added complexity; no chimney/dormer/signage invented. Footprint is a merged rectangle but the wing distinction is now modelled, so fit rises above the bar.
