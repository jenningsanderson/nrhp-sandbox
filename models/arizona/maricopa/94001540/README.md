---
nrhp_ref: '94001540'
name: Doughterty, J. B., and C. W. Peterson House
state: arizona
county: maricopa
city: Phoenix
address: 2141--2143 W. Washington St.
gers_id: 39b489bd-84d9-4585-8847-44a83c911cad
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.1042355
lat: 33.447725
eave_height_m: 6.8
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001540.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001540.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001540
sculpt: sculpt.py
anchor:
  lon: -112.1042355
  lat: 33.447725
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000cc2ac7bfaa065cc02db0c7444ab94040cc2ac7bfaa065cc0d5e940d653b94040b99ff8d6ac065cc0d5e940d653b94040b99ff8d6ac065cc02db0c7444ab94040cc2ac7bfaa065cc02db0c7444ab94040
  bbox:
  - -112.1042993
  - 33.447579
  - -112.1041717
  - 33.447871
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94001540 — Doughterty, J. B., and C. W. Peterson House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1899 Queen Anne, 2-story red brick 25x40ft shallow rectangular plan, random stone foundation, high-pitched hip-gable asphalt roof, facade corner turret with open 2nd-story balcony on wood columns and conical cap, facade verandah supporting 2nd-story balcony on turned posts, hipped ventilator dormer, intersecting gable with false half-timbering/stucco.

## Match decision

Chosen GERS `39b489bd-84d9-4585-8847-44a83c911cad` v2, score 26.8, dist 13.2 m,
area 382.6 m². identity_held: nearest footprint 383m2/32m long is merged lot building(s), score 26.8; shrunk to documented 25x40ft at front (north) end near point, turret modelled
Anchor = footprint ring vertex-mean (-112.10423550, 33.44772500), never the NRHP point
(-112.10425766399999, 33.44799044600006). Model centre offset (-1.13, 7.69) m in the uv frame;
model bbox kept within the footprint bbox (shrunk to documented dimensions where
the footprint is merged/replacement, flagged identity_held above).

## Model / stages / palette / heights

1. Massing: documented 7.6×12.2 m main range (u at 0°, front at +v),
   roof form per nomination, secondary ranges roofed with valleys at junctions,
   walls/roofs panelized ~1.5–1.8 m.
2. Openings/features: flat dark strip-panel openings (proud, trim backing,
   sub-panels ≤1.1 m) in dense rhythm on front, sides and rear; open colonnade
   porch where documented; no invented chimneys/dormers/signage.
3. Refinement: cornice/frieze band, documented chimneys/dormers only (chimney
   tops within total height), gable ventilators/vigas/balcony where documented.

Palette WALL [0.55, 0.24, 0.16, 1] texture `brick` (documented material colour, encoded
via `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)`),
ROOF [0.3, 0.28, 0.26, 1], ACCENT dark glass only [0.07, 0.09, 0.11, 1]. Flat roofs pale inset;
terracotta only where clay tile documented.
Heights eave 6.8 m / total 9.6 m from nomination dimensions/form and photo
proportion. Gaps/inference flagged in held_reason; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge largest discrepancy; identity caps stand): sides 5->3 bays/floor, front/rear sparse clear of turret (0.85m); corner turret open 2nd-story balcony deck/rail/columns + conical cap enlarged, verandah three turned posts + 2nd-story balcony rail, false half-timber gable and tall chimney; merged identity cap stands.
   Sub-panels ≤1.1 m, no opening overlaps; wall colour retained via
   `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)`.

## Judge reviews

# Judge — 94001540 (az8-13 Maricopa, independent judge, did not sculpt)

Scores: 3/2.5/2.5/3.5/2 = 2.70
Verdict: HELD
Largest discrepancy: Corner turret with open 2nd-story balcony/conical cap and facade verandah/2nd-story balcony are tiny/missing; false half-timber gable absent
footprintProblem: merged

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3; identity caps applied.

## Critique (NPS Section 7 + Photos in cache-az8-13 vs candidate render; palette/wall colour encoded in sculpt.py/README)
Two-story red-brick hip-gable mass is present, but Queen Anne identity features that dominate NPS photo are not legible at correct scale/place. Nearest footprint 383m2/32m is merged lot building(s) score26.8, shrunk to 25x40ft. Hipped ventilator dormer generic.

## Regression / detail check
Stage-3 candidate vs stage-1/2 rounds: no stage-5 fix yet. Openings are flat dark strip/X-triangulated panels — regularity/bay rhythm checked against evidence; where denser or more irregular than documented sash/doors, openings capped. Silhouette details checked (porch/veranda, dormers, chimneys, ventilators, turret/dome/parapet/vigas/balcony as applicable); no invented signage, statues or spires found. Complexity without evidence noted above rather than rewarded.

## Re-judge (stage-5 candidate=rounds/stage-5.gltf vs cache-az8-13 NPS Section 7/Photos; wall colour encoded; regression vs stage-3)
Final scores: 3.5/3/3/3.5/2 = 3.00
Verdict: HELD
Largest discrepancy: Merged 383m2 footprint score26.8; corner turret/balconies still small vs Queen Anne photo, half-timber gable not legible
footprintProblem: merged

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3; identity caps applied. Separate re-judge, not sculptor/judge/fixer.

Critique: Stage-5 thinned bays 5->3/floor, enlarged turret balcony deck/rail/columns + conical cap and verandah/2nd-story rail; red-brick palette retained, no bbox regression. Turret remains underscaled/misplaced relative to facade corner in render. Merged identity cap stands. Openings remain flat dark panels (X is render triangulation); judged on count/rhythm/regularity, not invented sash detail. No invented signage/statues/spires; silhouette details (porch/veranda, dormers, chimneys, turret/balcony/vigas/parapet as applicable) checked against NPS evidence.
