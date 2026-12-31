---
nrhp_ref: '86002159'
name: Superintendent's Residence
state: arizona
county: yavapai
city: Cottonwood
address: 315 S. Willard
gers_id: b61790f8-d4f8-49b8-afa9-01bd33a260c2
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.0265889625
lat: 34.7338440625
eave_height_m: 3.6
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002159.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002159.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002159
sculpt: sculpt.py
anchor:
  lon: -112.0265889625
  lat: 34.7338440625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000002d5c5661b3015cc07fb4498ff05d41406280e959b5015cc0deea94a2f05d4140689ce161b5015cc015c20f73ee5d4140c1d0d9b8b4015cc06ec5596cee5d41405caca8c1b4015cc05875560bec5d4140eda3ae10b1015cc0c3876de6eb5d4140346a1904b1015cc0200e6d5bef5d41404bba1c65b3015cc06802ea72ef5d41402d5c5661b3015cc07fb4498ff05d4140
  bbox:
  - -112.0266957
  - 34.7337616
  - -112.0264292
  - 34.7339061
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86002159 — Superintendent's Residence

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate).
Status held: awaiting re-judge after stage-5 fix (stage-3 judge scores in JUDGE.md).

## Evidence (Section 7 read; Photos PDF viewed)

1914 1.5-story brick Craftsman Bungalow, 35x45 ft, hipped-gable roof with dormer, rolled-asphalt sheathing, exposed rafters, 1/1 double-hung windows, wood entry door at side with lights, three enclosed verandah porches, concrete-over-brick foundation. Text form + Photos p.1 viewed (house screened by trees).

## Match decision

Chosen GERS `b61790f8-d4f8-49b8-afa9-01bd33a260c2` v3, score 90.0, dist 0.0 m,
area 295.1 m², sources OpenStreetMap, Microsoft ML Buildings. score 90 point-in-footprint; L footprint 295m2 includes east garage/rear extension, so house modelled as west L sub-blocks inside outline, not bbox.
Margin vs next listed candidate score: 65.2. Anchor = footprint ring
vertex-mean (-112.0265889625, 34.7338440625), never the NRHP point [-112.02659954699999, 34.733771674000025].
Identity flag (stage 3): identity_held: footprint merged with garage extension, house sub-block inferred from 35x45ft dims.

## Model / stages / palette / heights

1. Massing: footprint-rooted sub-block(s) on footprint axes (u at 0°),
   roof form per nomination; cross-gable/porch volumes kept as separate
   intersecting/attached volumes where documented, not collapsed to bbox.
2. Openings/features: bay rhythm, doors and windows on modelled walls only.
3. Refinement: parapets/bands, porches attached and legible, chimneys/dormers
   only where evidenced, signage band where documented (lettering not modelled).

5. Fix (judge 3.30 HELD, largest: one open verandah vs three enclosed porches + L sprawl): compact L core inside documented 35x45 ft (10.7x13.7 m) envelope (south pulled from v-8.7 to -6.9), three enclosed verandah porches N/E/S with brick sills, dark glazing, cream mullions and solid roofs (open columns/rail removed), side entry through east verandah, exposed-rafter brackets, dark glazing accent. Caveat: footprint still garage-merged (merged); exact porch sides inferred, house sub-block placement unverified.

Heights eave 3.6 m / total 5.8 m from nomination
stories/dimensions and photo proportion. Palette wall [0.55, 0.3, 0.22, 1], roof
[0.3, 0.27, 0.25, 1], accent [0.16, 0.2, 0.22, 1], texture brick — from documented
materials, not generic tan. Gaps/inference flagged in held_reason and match
decision; unseen elevations follow documented rhythm. Mapillary not used —
NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 86002159

Scores: 3/3.5/3/4/3 = 3.30
Verdict: HELD
Largest discrepancy: only one open verandah porch is modelled versus three enclosed verandah porches, and the L sub-blocks sprawl across the garage-merged footprint
footprintProblem: merged

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Judge did not sculpt this building. Evidence: nomination Text Section 7 / README evidence summary and Photos PDF page image from cache-az5-3, compared with a fresh render of candidate.gltf (pipeline/render_gltf_png.py) and the sculpt geometry/opening placement. Front elevations on the far side of the isometric render were verified from geometry, not penalised for viewpoint.

Critique: 1.5-storey massing, hipped roofs, dormer and regular 1/1-type openings are legible; brick palette/texture matches, though the render washes walls pale. House is larger/less compact than the documented 35x45 ft bungalow and exposed rafters/enclosed porches are not convincingly shown.

Regression/detail check: Windows are regular and not over-complicated; dormer is a real dormer (not a spire/finial), no invented chimney/signage. No regression beyond porch simplification.

## Re-judge after stage-5 fix (separate critical judge, not sculptor/fixer)

Final scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: garage-merged footprint with inferred house sub-block/porch sides, and the three enclosed verandahs read as oversized dark-glass boxes
footprintProblem: merged

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, none<3, footprint>=3.
Evidence: nomination Section 7/physical description and Photos PDF image from cache-az5-2/cache-az5-3, README match/palette/stage-5 note, fresh renders of candidate.gltf (= rounds/stage-5.gltf by hash) and rounds/stage-3.gltf for regression comparison. Renderer is tan/texture-blind; materials judged from README palette/texture.

Critique: Compact L core inside the documented 35x45 ft envelope, three enclosed verandah porches N/E/S with brick sills/dark glazing/cream mullions/solid roofs, side entry, exposed-rafter brackets and dormer address the stage-3 single open porch/sprawl vs Section 7/photo. Brick palette from README; porch glazing dominates openings.

Regression/detail check: Improvement in porch count/compactness with regular windows and a real dormer (not spire/finial), no invented chimney/signage. Dark porch glazing is over-scaled detail, not window-shape regression; merged footprint caps score.
