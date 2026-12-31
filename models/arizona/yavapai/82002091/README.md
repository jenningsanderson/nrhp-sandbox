---
nrhp_ref: '82002091'
name: Goldwater, Henry, House
state: arizona
county: yavapai
city: Prescott
address: 217 E. Union St.
gers_id: 76e469df-6a20-4a04-8fa1-50cb5232b4a5
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.4662402
lat: 34.5405664
eave_height_m: 6.8
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002091.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002091.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002091
sculpt: sculpt.py
anchor:
  lon: -112.4662402
  lat: 34.5405664
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000021acc612d61d5cc035cf11f92e45414021acc612d61d5cc074ee76bd34454140afeaac16d81d5cc074ee76bd34454140afeaac16d81d5cc035cf11f92e45414021acc612d61d5cc035cf11f92e454140
  bbox:
  - -112.466314
  - 34.540496
  - -112.466191
  - 34.540672
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.0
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

# 82002091 — Goldwater, Henry, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate, no model).
Status held: awaiting re-judge after stage-5 fix; identity assumptive nearest 9.9m score below threshold; complex footprint incl rear porch.

## Evidence (Section 7 read; Photos PDF viewed)

1894 Late Queen Anne 2.5-story wood frame facing north, irregular massing, steep roof ridge parallel front, offset front gable extension with conical roof over rounded NW corner, 2 rear gabled dormers, 1-story hipped enclosed rear porch, wood shingles, offset entry porch + balcony above, bay windows, hexagonal dormer over bay, multipane stair window east, shingled gable heads with paired windows. Oblique photo viewed (chimney visible). NPS Text+Photos PDFs cached in tranche cache-az5-2; Mapillary not used.

## Match decision

Chosen GERS `76e469df-6a20-4a04-8fa1-50cb5232b4a5` v2, score 30.1, dist 9.9 m,
area 219.4 m², sources OpenStreetMap, Microsoft ML Buildings. nearest 9.9m score30.1 margin14.8, 219m2; assumptive road match.
Identity: identity_held: nearest 9.9m on Union St, score30.1 below 34; footprint long N-S includes rear porch.
Anchor = footprint ring vertex-mean (-112.4662402, 34.5405664), never the NRHP point [-112.46610937399998, 34.54073032700006].

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit blocks on footprint axes (u at 90°),
   roof/porch/tower massing per nomination; cross-gables kept separate where documented.
2. Openings/features: bay rhythm, doors/windows on modelled walls (not bbox), porches attached.
3. Refinement: bands/cornices, rails, signage bands (lettering not modelled), chimneys/dormers only where documented/photographed.

Palette wall [0.45, 0.52, 0.46, 1] / roof [0.38, 0.32, 0.27, 1] / accent [0.9, 0.86, 0.76, 1], texture clapboard, from
documented materials (B&W photos; colour inferred from material, flagged).
Heights eave 6.8 m / total 9.8 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
5. Stage-5 fix (judge largest discrepancy): rear enclosed porch shrunk to subordinate hipped addition; front door/window overlap removed; paired gable-head windows, hexagonal dormer, turret trim ring.

## Judge reviews

# Independent judge — 82002091 Goldwater, Henry, House

Scores: 3/2.5/3.5/3/3 = 3.00
Verdict: HELD
Largest discrepancy: oversized one-storey rear enclosed porch/footprint elongation dominates the irregular 2.5-storey Queen Anne mass
footprintProblem: complex

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5).
Pass bar: mean>=3.5, none<3, footprint>=3. Judge did not sculpt this building.
Evidence: nomination Section 7 text and Photos PDF from cache-az5-2, README match
decision, and stage-3 candidate render (candidate.gltf hash equals rounds/stage-3.gltf;
flat renderer ignores wall texture, so materials judged from palette/texture in sculpt.py/README).

Critique: Steep main roof, offset front gable, conical roof over rounded corner, rear dormers, entry porch/balcony, bay and chimney are present. Front door and a window overlap at the same front position (t=0.18), multipane stair window/hexagonal dormer are generic arch/pyramid approximations, and shingled gable heads/paired windows are weak. Identity assumptive nearest 9.9 m, score below threshold.

Regression/detail check: Stage1->3 adds dormers/chimney/rail; overlapping front door/window is a clear opening regression to remove. Cone-vs-spire silhouette is correct in kind (conical turret), dormer shape needs checking.

## Re-judge after stage-5 fix (separate critical judge, not sculptor/fixer)

Final scores: 3.5/3.5/4/3/3 = 3.40
Verdict: HELD
Largest discrepancy: complex elongated footprint/assumptive identity at 9.9 m (score below threshold) and front porch/balcony composition is weak from the render side
footprintProblem: complex

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, none<3, footprint>=3.
Evidence: nomination Section 7/physical description and Photos PDF image from cache-az5-2/cache-az5-3, README match/palette/stage-5 note, fresh renders of candidate.gltf (= rounds/stage-5.gltf by hash) and rounds/stage-3.gltf for regression comparison. Renderer is tan/texture-blind; materials judged from README palette/texture.

Critique: Rear enclosed porch is now a subordinate hipped addition (depth 22.2 m to 16.9 m bbox), front door/window overlap removed, paired gable-head windows, hexagonal dormer and turret trim ring added; steep roof, offset gable, conical rounded corner, rear dormers, bay, chimney and multipane stair window match Section 7/photo in kind. Green siding/shingle palette only partly evidenced.

Regression/detail check: Regression fixed: overlapping opening gone, windows regular, cone-vs-spire correct in kind, hexagonal dormer documented. Complexity is evidence-led; identity/footprint and materials hold it below the bar.
