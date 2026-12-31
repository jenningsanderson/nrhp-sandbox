---
nrhp_ref: '78003253'
name: Sewall House
state: arizona
county: yavapai
city: Prescott
address: 220 N. Mt. Vernon
gers_id: f7ffa2eb-09fa-4394-875e-0e110db841e1
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.463574
lat: 34.5440378
eave_height_m: 6.6
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78003253.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78003253.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78003253
sculpt: sculpt.py
anchor:
  lon: -112.463574
  lat: 34.5440378
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000bbf083f3a91d5cc0056d72f8a44541400de36e10ad1d5cc0056d72f8a44541400de36e10ad1d5cc090d8ee1ea0454140bbf083f3a91d5cc090d8ee1ea0454140bbf083f3a91d5cc0056d72f8a4454140
  bbox:
  - -112.463688
  - 34.543949
  - -112.463498
  - 34.544097
publishable: false
footprint_problem: too-big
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

# 78003253 — Sewall House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate, no model).
Status held: awaiting re-judge after stage-5 fix; identity assumptive nearest 18m; footprint 285m2 too-big vs 167m2 plan.

## Evidence (Section 7 read; Photos PDF viewed)

1893 Queen Anne/Shingle 2.5-story wood frame, 40x45ft, asymmetrical multiple gables not at common crest, round SE turret, shingled/siding walls, front porch + second-story deck. Photo front/side from SE viewed. NPS Text+Photos PDFs cached in tranche cache-az5-2; Mapillary not used.

## Match decision

Chosen GERS `f7ffa2eb-09fa-4394-875e-0e110db841e1` v2, score 22.0, dist 18.0 m,
area 285.0 m², sources OpenStreetMap, Microsoft ML Buildings. nearest 18.0m, score22.0; next 46.6m2 fragment and 278m2 long block rejected on size/shape.
Identity: identity_held: assumptive nearest <=25m on Mt. Vernon; footprint larger than 40x45ft nomination plan, may include porch/turret/additions.
Anchor = footprint ring vertex-mean (-112.463574, 34.5440378), never the NRHP point [-112.46330116799999, 34.544093591000035].

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit blocks on footprint axes (u at 0°),
   roof/porch/tower massing per nomination; cross-gables kept separate where documented.
2. Openings/features: bay rhythm, doors/windows on modelled walls (not bbox), porches attached.
3. Refinement: bands/cornices, rails, signage bands (lettering not modelled), chimneys/dormers only where documented/photographed.

Palette wall [0.92, 0.9, 0.84, 1] / roof [0.32, 0.28, 0.25, 1] / accent [0.16, 0.28, 0.22, 1], texture clapboard, from
documented materials (B&W photos; colour inferred from material, flagged).
Heights eave 6.6 m / total 10.4 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
5. Stage-5 fix (judge largest discrepancy): shrunk to documented 40x45ft plan centred in oversize footprint; turret glazed S/SE/E with trim ring and distinct cone, differing gable crests, south windows on modelled south wall.

## Judge reviews

# Independent judge — 78003253 Sewall House

Scores: 2.5/2.5/3/3.5/2 = 2.70
Verdict: HELD
Largest discrepancy: oversize 285 m2 footprint/model mass vs 40x45 ft (167 m2) plan, so the asymmetrical Queen Anne composition reads as two large gabled blocks rather than the compact house in the SE photo
footprintProblem: too-big

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5).
Pass bar: mean>=3.5, none<3, footprint>=3. Judge did not sculpt this building.
Evidence: nomination Section 7 text and Photos PDF from cache-az5-2, README match
decision, and stage-3 candidate render (candidate.gltf hash equals rounds/stage-3.gltf;
flat renderer ignores wall texture, so materials judged from palette/texture in sculpt.py/README).

Critique: Round SE turret, front porch/second-storey deck rail and cross-gables are present, but turret is largely blank, its cone merges into the main roof, multiple gables do not read at differing crests, and several coded south windows sit on an interior line (v=-6.5) not the modelled south wall (v=-9.8). Openings are regular but sparse on visible elevations. Shingle/siding palette is plausible from B&W evidence; identity remains assumptive nearest at 18 m.

Regression/detail check: Stage1->3 adds porch/turret/openings/rail without irregular window shapes; candidate hash equals stage-3. No statue/spire-type silhouette error, but turret cone is under-read. Fix scale/footprint first, then turret windows and gable hierarchy.

## Re-judge after stage-5 fix (separate critical judge, not sculptor/fixer)

Final scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: oversize 285 m2 assumptive footprint (18 m) still roots a documented-size house at an unverified position/scale, and the main roof/gable hierarchy remains bulky
footprintProblem: too-big

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, none<3, footprint>=3.
Evidence: nomination Section 7/physical description and Photos PDF image from cache-az5-2/cache-az5-3, README match/palette/stage-5 note, fresh renders of candidate.gltf (= rounds/stage-5.gltf by hash) and rounds/stage-3.gltf for regression comparison. Renderer is tan/texture-blind; materials judged from README palette/texture.

Critique: Stage-5 shrink to the 40x45 ft plan is real (bbox 19.6x17.0 m to 12.9x14.4 m): compact asymmetrical mass, glazed round SE turret with distinct cone/trim, differing crests and south windows on the modelled wall now read against Section 7/photo. Openings remain sparse/blank on one long elevation and porch/deck are small. Pale clapboard/shingle palette plausible; renderer tan/texture-blind, materials from README palette.

Regression/detail check: No regression vs stage-3: turret glazing and window relocation are evidence-based, windows regular, no invented chimney/signage; cone is now a turret cone, not a spire. Footprint identity/scale caps the score.
