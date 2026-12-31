---
nrhp_ref: '83003496'
name: Mormon Church
state: arizona
county: yavapai
city: Prescott
address: 126 N. Marina St.
gers_id: 68a9c159-44a7-4f12-924a-598854a0d591
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.46764348
lat: 34.54289616
eave_height_m: 6.0
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003496.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003496.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003496
sculpt: sculpt.py
anchor:
  lon: -112.46764348
  lat: 34.54289616
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000bc934f8fed1d5cc0e8a628f27f4541405b20e637f11d5cc047dd7305804541401f7b6242f11d5cc05c188e8c7a4541409e35898bed1d5cc0fde142797a45414015979988ed1d5cc055b142db7b4541405273034feb1d5cc0323784cf7b45414076d6b848eb1d5cc0a7a32df87e454140b0726891ed1d5cc060ddc2047f454140bc934f8fed1d5cc0e8a628f27f454140
  bbox:
  - -112.4678503
  - 34.5428001
  - -112.4674856
  - 34.5429694
publishable: false
footprint_problem: complex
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

# 83003496 — Mormon Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate, no model).
Status held: awaiting re-judge after stage-5 fix; identity T-plan candidate at 18.7m after rejecting merged nearest; complex/oversize footprint.

## Evidence (Section 7 read; Photos PDF viewed)

1928 neo-Colonial Mormon church, rusticated native blue granite, 2 stories over partial basement, intersecting gable roofs over symmetrical T plan long axis E-W, entries flanking long axis, heavy lintels/sills, stepped arches over doors, fish-scale asbestos tile roof, boxed eaves, simulated clay tile rake/ridge, 12/12 main + 6/6 basement windows. East facade photo viewed. NPS Text+Photos PDFs cached in tranche cache-az5-2; Mapillary not used.

## Match decision

Chosen GERS `68a9c159-44a7-4f12-924a-598854a0d591` v1, score 21.3, dist 18.7 m,
area 515.6 m², sources OpenStreetMap. nearest 7515230f 1242m2/9.0m rejected as merged rectangle; chosen 515m2 T-shaped at 18.7m score21.3 by plan/address convergence.
Identity: identity_held: merged 1242m2 nearest rejected; T-plan candidate at 18.7m chosen.
Anchor = footprint ring vertex-mean (-112.46764348, 34.54289616), never the NRHP point [-112.46756807799994, 34.54312942700005].

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit blocks on footprint axes (u at -0.7°),
   roof/porch/tower massing per nomination; cross-gables kept separate where documented.
2. Openings/features: bay rhythm, doors/windows on modelled walls (not bbox), porches attached.
3. Refinement: bands/cornices, rails, signage bands (lettering not modelled), chimneys/dormers only where documented/photographed.

Palette wall [0.36, 0.43, 0.53, 1] / roof [0.38, 0.34, 0.3, 1] / accent [0.62, 0.34, 0.22, 1], texture stone, from
documented materials (B&W photos; colour inferred from material, flagged).
Heights eave 6.0 m / total 9.2 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
5. Stage-5 fix (judge largest discrepancy): modest symmetrical T-plan (N-S crossbar, E-W stem) centred in complex footprint; blue-granite palette, heavy lintels/sills, stepped entry arches flanking long axis.

## Judge reviews

# Independent judge — 83003496 Mormon Church

Scores: 3/3/2.5/3/2.5 = 2.80
Verdict: HELD
Largest discrepancy: two oversized intersecting blocks with largely blank side walls overwhelm the symmetrical T-plan granite church; identity is a size/plan-fit candidate at 18.7 m after rejecting a merged nearest
footprintProblem: complex

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5).
Pass bar: mean>=3.5, none<3, footprint>=3. Judge did not sculpt this building.
Evidence: nomination Section 7 text and Photos PDF from cache-az5-2, README match
decision, and stage-3 candidate render (candidate.gltf hash equals rounds/stage-3.gltf;
flat renderer ignores wall texture, so materials judged from palette/texture in sculpt.py/README).

Critique: Intersecting gables, east gable paired upper window, small arched vent, lower windows/basement lights, side arch entries and clay-tile ridge accents are present. Heavy lintels/sills, stepped door arches and rusticated blue-granite texture do not read; openings on long walls are generic and sparse in render.

Regression/detail check: Stage1->3 adds regular openings/ridge accents; no window-shape regression, but massing complexity is not evidence-led at this scale. No invented tower/spire; fix T-plan proportions and entry detail.

## Re-judge after stage-5 fix (separate critical judge, not sculptor/fixer)

Final scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: complex/oversize T-plan candidate footprint at 18.7 m after rejecting a merged nearest; long side walls remain comparatively blank
footprintProblem: complex

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, none<3, footprint>=3.
Evidence: nomination Section 7/physical description and Photos PDF image from cache-az5-2/cache-az5-3, README match/palette/stage-5 note, fresh renders of candidate.gltf (= rounds/stage-5.gltf by hash) and rounds/stage-3.gltf for regression comparison. Renderer is tan/texture-blind; materials judged from README palette/texture.

Critique: Modest symmetrical T-plan centred in the footprint (34.1x19.5 m to 22.8x14.8 m bbox), intersecting gables, blue-granite palette, heavy lintels/sills and stepped entry arches now read against Section 7/east photo. Openings are regular but sparse/generic on long walls; rusticated granite texture judged from README palette/texture, render tan-blind.

Regression/detail check: No window-shape regression and no invented tower/spire; massing simplification is an improvement over stage-3 oversized blocks. Entry/lintel detail evidence-based; footprint identity caps score.
