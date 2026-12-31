---
nrhp_ref: '94001531'
name: Hadsell, Burgess A., House
state: arizona
county: maricopa
city: Phoenix
address: 1001 E. Fillmore St.
gers_id: de6234d0-52b5-4686-8a47-501c77e9a2bd
overture_version: 2
status: held
held_reason: 'identity_held: footprint 132m2 includes east Bungalow addition+veranda'
lon: -112.06028905
lat: 33.45466485
eave_height_m: 3.4
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001531.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001531.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001531
sculpt: sculpt.py
anchor:
  lon: -112.06028905
  lat: 33.45466485
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f4cc81d4dc035cc056c15e1734ba404053ecc3d5dc035cc0db21b4d430ba4040553ab3b8da035cc0b1a206d330ba4040f51a71b7da035cc02d42b11534ba4040f4cc81d4dc035cc056c15e1734ba4040
  bbox:
  - -112.0603537
  - 33.454615
  - -112.0602244
  - 33.4547147
publishable: false
footprint_problem: complex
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
  held_reason: 'identity_held: footprint 132m2 includes east Bungalow addition+veranda'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94001531 — Hadsell, Burgess A., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate, round-2 fix).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

ca.1893 Gothic Revival, 1-story brick, original 15x28ft, steep gable rolled-asphalt roof, stone foundation, wraparound hip-roof veranda square wood posts, 1/1 or fixed wood windows, two off-center entries, boxed eaves/frieze, triangular gable ventilators; ca.1920 hip-roof board-and-batten east addition.

## Match decision

Chosen GERS `de6234d0-52b5-4686-8a47-501c77e9a2bd` v2, score 90.0, dist 0.0 m,
area 131.8 m². identity_held: footprint 132m2 includes east Bungalow addition+veranda; modelled documented 15x28ft main + east addition within footprint
Anchor = footprint ring vertex-mean (-112.06028905, 33.45466485), never the NRHP point
(-112.06022785299996, 33.45468824400007). Model centre offset (-0.35, -1.00) m in the uv frame;
model bbox kept within the footprint bbox (shrunk to documented dimensions where
the footprint is merged/replacement, flagged identity_held above).

## Model / stages / palette / heights

1. Massing: documented 5.2×8.6 m main range (u at 0°, front at +v),
   roof form per nomination, secondary ranges roofed with valleys at junctions,
   walls/roofs panelized ~1.5–1.8 m.
2. Openings/features: flat dark strip-panel openings (proud, trim backing,
   sub-panels ≤1.1 m) in dense rhythm on front, sides and rear; open colonnade
   porch where documented; no invented chimneys/dormers/signage.
3. Refinement: cornice/frieze band, documented chimneys/dormers only (chimney
   tops within total height), gable ventilators/vigas/balcony where documented.

Palette WALL [0.55, 0.24, 0.16, 1] texture `brick` (documented material colour, encoded
via `write_model(..., stage=6, texture_from_stage=6, wall_color_from_stage=6)`),
ROOF [0.3, 0.28, 0.26, 1], ACCENT dark glass only [0.07, 0.09, 0.11, 1]. Flat roofs pale inset;
terracotta only where clay tile documented.
Heights eave 3.4 m / total 6.4 m from nomination dimensions/form and photo
proportion. Gaps/inference flagged in held_reason; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge largest discrepancy; identity caps stand): regularized to discrete 1/1/fixed windows (front 1, sides/rear 2 each, 0.85m), two off-center front entries clear of windows, wraparound veranda square-post row + beam emphasized; identity/complex cap stands.
   Sub-panels ≤1.1 m, no opening overlaps; wall colour retained via
   `write_model(..., stage=6, texture_from_stage=6, wall_color_from_stage=6)`.

6. Stage-6 round-2 fix (re-judge largest discrepancy: wraparound veranda fragmentary, no continuous deck/beam): one continuous wood deck with dark fascia wrapping front + west + east return (east run stops at the ca.1920 addition that replaced that veranda length), continuous beam at one height on all three runs, square wood posts deck-to-beam with shared corners, unified veranda roof (front hip + shed returns) at a single 3.14 m eave line; plus documented depth — stone foundation bands, board-and-batten battens and discrete windows on the east addition, triangular/pointed-arch gable ventilators front and rear, entry steps. Wall colour retained via `write_model(..., stage=6, texture_from_stage=6, wall_color_from_stage=6)`; `rounds/stage-6.gltf` = candidate. Identity/complex footprint cap unchanged; no GERS/footprint/anchor change.

## Judge reviews

# Judge — 94001531 (az8-13 Maricopa, independent judge, did not sculpt)

Scores: 3.5/2.5/3/3.5/3.5 = 3.20
Verdict: HELD
Largest discrepancy: Dense invented X-panel openings vs discretely located 1/1/fixed windows and two off-center entries; wraparound veranda only fragmentary in render
footprintProblem: complex

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3; identity caps applied.

## Critique (NPS Section 7 + Photos in cache-az8-13 vs candidate render; palette/wall colour encoded in sculpt.py/README)
Steep gable main range plus east hip addition and brick/asphalt palette match Section 7/photo; triangular ventilator present. But veranda should wrap with square posts on wood deck, and openings are far denser/more irregular than documented. Footprint score-90 point-in but 132m2 includes addition+veranda, so complex cap.

## Regression / detail check
Stage-3 candidate vs stage-1/2 rounds: no stage-5 fix yet. Openings are flat dark strip/X-triangulated panels — regularity/bay rhythm checked against evidence; where denser or more irregular than documented sash/doors, openings capped. Silhouette details checked (porch/veranda, dormers, chimneys, ventilators, turret/dome/parapet/vigas/balcony as applicable); no invented signage, statues or spires found. Complexity without evidence noted above rather than rewarded.

## Re-judge (stage-5 candidate=rounds/stage-5.gltf vs cache-az8-13 NPS Section 7/Photos; wall colour encoded; regression vs stage-3)
Final scores: 3.5/3.5/3/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Wraparound veranda still fragmentary (corner posts, no continuous deck/beam legible) despite discrete openings
footprintProblem: complex

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3; identity caps applied. Separate re-judge, not sculptor/judge/fixer.

Critique: Stage-5 regularized openings to discrete 1/1/fixed and cleared two off-center entries; steep gable + east hip addition and encoded brick/asphalt wall colour retained. Regression vs stage-3: none in massing/bbox, openings sparser and more regular; veranda feature remains under-modelled, so features capped at 3. Identity: score-90 point-in footprint includes addition+veranda (complex), footprint 3.5. Openings remain flat dark panels (X is render triangulation); judged on count/rhythm/regularity, not invented sash detail. No invented signage/statues/spires; silhouette details (porch/veranda, dormers, chimneys, turret/balcony/vigas/parapet as applicable) checked against NPS evidence.

## Re-judge (stage-6)
Final scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: East board-and-batten addition shares main brick-red wall colour; footprint includes addition+veranda
footprintProblem: complex

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3; identity caps applied. Separate re-judge, not sculptor/judge/fixer. Candidate verified byte-identical to rounds/stage-6.gltf; wall baseColorFactor [0.55,0.24,0.16,1] encoded in candidate (brick), roof asphalt grey.

Critique: Stage-6 fixes the stage-5 largest discrepancy: continuous wood deck with fascia, continuous beam at one height and square posts deck-to-beam now wrap front+west+east return (east stops at ca.1920 addition), unified veranda roof at single eave, legible at render edges vs NPS photo wraparound hip-roof veranda. Steep gable main + east hip addition, triangular/pointed gable ventilators front/rear, stone foundation bands, addition battens/discrete windows and entry steps added from Section 7 evidence. Discrete 1/1/fixed openings and two off-center entries retained. Regression/detail vs stage-3/5: no massing/bbox regression, openings remain sparse/regular (X is render triangulation, judged on count/rhythm), no invented signage/statues/spires/chimneys/dormers; silhouette details checked. Features raised 3→3.5; footprint complex cap (132m2 includes addition+veranda, score-90 point-in) holds footprint at 3.5.
