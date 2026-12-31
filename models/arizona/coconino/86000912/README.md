---
nrhp_ref: '86000912'
name: Brannen-Devine House
state: arizona
county: coconino
city: Flagstaff
address: 209 E. Cottage
gers_id: 72a2f46e-e969-4b93-9897-e722a162ae71
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.64746577
lat: 35.19460547
eave_height_m: 3.4
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000912.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000912.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000912
sculpt: sculpt.py
anchor:
  lon: -111.64746577
  lat: 35.19460547
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000442c071f6fe95bc019987043e7984140212812a76ee95bc023545f4ce998414079c9ffe46fe95bc0c4318111ea984140dfbf1eb86fe95bc0cf4fccd5ea9841401a790f8670e95bc02e104e55eb9841400e277a2a71e95bc03cb0d293e8984140436beae170e95bc04287af65e89841406d18aa0771e95bc04ed944c1e7984140a35fb6f86fe95bc0072d7f19e7984140a331a4d46fe95bc042a154b1e7984140442c071f6fe95bc019987043e7984140
  bbox:
  - -111.6475321
  - 35.1945526
  - -111.6473787
  - 35.1946818
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86000912 — Brannen-Devine House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate).
Status held: stage-5 fix candidate awaiting independent re-judge (see JUDGE.md for stage-3 scores/verdict).

## Evidence (photos-only (inventory form), text not digitized)

Text not digitized; Photos PDF is Arizona inventory form+photo viewed: 1892 1-story Queen Anne cottage, brick on stone foundation, 30x40 ft, gable roof asphalt shingles, box cornice with returns, 1/1 double-hung + 5/1 fixed sash, offset/recessed wood entry, wood deck porch only (canopy removed), carved brackets/shingle gable/brick quoins, brick chimney in photo.

## Match decision

Chosen GERS `72a2f46e-e969-4b93-9897-e722a162ae71` v2, score 27.1, dist 12.9 m,
area 116.1 m², sources OpenStreetMap, Microsoft ML Buildings, candidate name None.
Nearest footprint 12.9 m, score 27.1, area 116.1 m2 matching 30x40 ft (111 m2) plan; no road/name evidence in candidate data, assumptive nearest<=25 m.
Identity: identity_held: assumptive nearest, size convergence only.
Anchor = footprint ring vertex-mean (-111.64746577, 35.19460547), never the NRHP point
(-111.64726042599995, 35.19454789800005).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at -110.99°,
   u -7.0..5.3 m, v -5.3..6.9 m), roof form per evidence;
   cross-gables kept as intersecting legs where documented.
2. Openings/features: bay rhythm, doors/windows on modelled walls (never bbox),
   porches attached to modelled walls and legible.
3. Refinement: bands/cornices, chimneys/dormers only where evidenced, signage
   bands (lettering not modelled), steps/rails/piers as documented.
5. Fix round (judge largest discrepancy): compact 30x40 ft cottage restored: side projections demoted to shallow low shed bays (no full cross-gabled wings), segmented quoins instead of full-height trim piers, cornice brackets added; openings regular vs stage-3.
   Regression vs stage-3 render-checked; no irregular/overlapping openings added.

Palette wall [0.55, 0.3, 0.24, 1] / roof [0.25, 0.24, 0.26, 1] / accent [0.16, 0.2, 0.24, 1], texture brick —
from evidence materials, not generic tan. Heights eave 3.4 m / total
5.6 m. Eave 3.4/total 5.6 m from 1-story form + photo proportion; Overture height 7.09 rejected as too tall for cottage.
Gaps/inference flagged in held_reason and match decision; unseen elevations
follow documented rhythm. Mapillary not used — NPS evidence as labelled above.

## Judge reviews

# Judge review - 86000912 Brannen-Devine House

Separate critical judge (not the sculptor), tranche az6-2. Compared candidate.gltf render and sculpt geometry against nomination Section 7 / inventory form and photos in cache-az6-2; renderer is tan/texture-blind, so materials scored from README palette/texture. Identity caps applied honestly per README identity_held flags.

Scores: 3/3.5/3/4/3 = 3.30
Verdict: HELD
Largest discrepancy: assumptive identity (score 27.1, 12.9 m, size convergence only) and two footprint wings modelled as full cross-gabled volumes, heavier than the compact 30x40 ft cottage in the inventory photo
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

Evidence is photos-only (text not digitized): 1-story Queen Anne brick cottage, gable roof, box cornice with returns, offset recessed entry, wood deck porch with canopy removed, shingle gable, brick quoins/chimney. Model gets brick palette, cornice band, deck, chimney and gable window, but main block plus both side wings over-complicates the silhouette; quoins read as full-height trim piers and carved brackets are absent. Openings are regular and plausible, unseen sides inferred.

Regression/detail: window rhythm regular, no overlapping complexity; chimney present, no dormers/signage invented. Identity cap applied to footprint fit.

## Re-judge after stage-5 fix - 86000912

Separate critical re-judge (not the sculptor/fixer), tranche az6-2. Rendered candidate.gltf (byte-identical to rounds/stage-5.gltf) and rounds/stage-3.gltf, compared against nomination Section 7 / inventory form and photos in cache-az6-2; renderer is tan/texture-blind, so materials scored from README palette/texture. Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Identity caps applied honestly per README identity_held flags.

Final scores: 3.5/3.5/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: assumptive identity (score 27.1, 12.9 m, size convergence only) remains, and segmented quoins read as X-bracing on the corners rather than brick quoins
footprintProblem: none

Stage-5 demotes both side projections to shallow low shed bays, restoring the compact 30x40 ft 1-story Queen Anne brick cottage silhouette vs the full cross-gabled wings of stage-3; box cornice/brackets, deck porch, chimney and gable window are present. Brick palette/texture in README is correct (renderer tan/texture-blind). Roof still reads heavy and unseen-side openings are inferred from the photos-only inventory evidence.

Regression/detail: openings stay regular with no overlapping complexity added vs stage-3; chimney present, no dormers/signage invented. Detail defect: quoin segmentation renders as diagonal X pattern, not alternating brick quoins. Identity cap keeps footprint fit at 3.
