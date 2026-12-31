---
nrhp_ref: '95001078'
name: Verde Park Pumphouse
state: arizona
county: maricopa
city: Phoenix
address: Jct. of 9th St. and Van Buren Ave.
gers_id: c9e4c8af-d707-4fba-83ee-30d1a596cacf
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.06138345
lat: 33.45245843
eave_height_m: 4.2
total_height_m: 4.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001078.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001078.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001078
sculpt: sculpt.py
anchor:
  lon: -112.06138345
  lat: 33.45245843
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e083d72eed035cc0d5b0df13ebb940408cde043aee035cc0ff2f8d15ebb94040219edb3aee035cc0181c6f3ce9b940407543ae2fed035cc0835c983be9b94040e083d72eed035cc0d5b0df13ebb94040
  bbox:
  - -112.0614154
  - 33.4524302
  - -112.0613515
  - 33.4524867
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95001078 — Verde Park Pumphouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1937 Verde Park Pumphouse, 1-story red brick Period Revival, flat built-up roof with surrounding parapet, concrete slab, common bond with recessed header courses surrounding building, entrance about ground level, simple rectangular plan.

## Match decision

Chosen GERS `c9e4c8af-d707-4fba-83ee-30d1a596cacf` v2, score 13.0, dist 27.0 m,
area 36.9 m². identity_held: rejected name-similar Grand Pyramid House 342m away; chosen nearest small 37m2 footprint 27m west, score 13.0, size fits pumphouse; identity unverified
Anchor = footprint ring vertex-mean (-112.06138345, 33.45245843), never the NRHP point
(-112.06106106699997, 33.452426321000075). Model centre offset (0.00, 0.00) m in the uv frame;
model bbox kept within the footprint bbox (shrunk to documented dimensions where
the footprint is merged/replacement, flagged identity_held above).

## Model / stages / palette / heights

1. Massing: documented 5.6×5.9 m main range (u at 90°, front at +v),
   roof form per nomination, secondary ranges roofed with valleys at junctions,
   walls/roofs panelized ~1.5–1.8 m.
2. Openings/features: flat dark strip-panel openings (proud, trim backing,
   sub-panels ≤1.1 m) in dense rhythm on front, sides and rear; open colonnade
   porch where documented; no invented chimneys/dormers/signage.
3. Refinement: cornice/frieze band, documented chimneys/dormers only (chimney
   tops within total height), gable ventilators/vigas/balcony where documented.

Palette WALL [0.55, 0.24, 0.16, 1] texture `brick` (documented material colour, encoded
via `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)`),
ROOF [0.78, 0.76, 0.7, 1], ACCENT dark glass only [0.07, 0.09, 0.11, 1]. Flat roofs pale inset;
terracotta only where clay tile documented.
Heights eave 4.2 m / total 4.7 m from nomination dimensions/form and photo
proportion. Gaps/inference flagged in held_reason; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge largest discrepancy; identity caps stand): invented openings removed: front entry only, one small window each side/rear (0.80m); header courses subdued, parapet cap + ground-level steps; unverified identity cap stands.
   Sub-panels ≤1.1 m, no opening overlaps; wall colour retained via
   `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)`.

## Judge reviews

# Judge — 95001078 (az8-13 Maricopa, independent judge, did not sculpt)

Scores: 3.5/2.5/3/3.5/2 = 2.90
Verdict: HELD
Largest discrepancy: Identity unverified: chosen 37m2 footprint 27m west score13.0; too many invented openings for simple pumphouse
footprintProblem: too-big

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3; identity caps applied.

## Critique (NPS Section 7 + Photos in cache-az8-13 vs candidate render; palette/wall colour encoded in sculpt.py/README)
Flat parapeted red-brick box and recessed header-course idea match, though white course stripes are exaggerated and mass reads too tall. Entrance about ground level generic. Rejected name-similar candidate was right, but chosen footprint is not defensible enough to pass.

## Regression / detail check
Stage-3 candidate vs stage-1/2 rounds: no stage-5 fix yet. Openings are flat dark strip/X-triangulated panels — regularity/bay rhythm checked against evidence; where denser or more irregular than documented sash/doors, openings capped. Silhouette details checked (porch/veranda, dormers, chimneys, ventilators, turret/dome/parapet/vigas/balcony as applicable); no invented signage, statues or spires found. Complexity without evidence noted above rather than rewarded.

## Re-judge (stage-5 candidate=rounds/stage-5.gltf vs cache-az8-13 NPS Section 7/Photos; wall colour encoded; regression vs stage-3)
Final scores: 3.5/3.5/3/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: Identity unverified: chosen 37m2 footprint 27m west score13.0
footprintProblem: too-big

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3; identity caps applied. Separate re-judge, not sculptor/judge/fixer.

Critique: Invented openings removed (front entry, one small window side/rear), header courses subdued, parapet cap/steps added — clear improvement, no regression vs stage-3. Flat parapeted red-brick pumphouse form/palette match. Unverified identity caps footprint at 2.0. Openings remain flat dark panels (X is render triangulation); judged on count/rhythm/regularity, not invented sash detail. No invented signage/statues/spires; silhouette details (porch/veranda, dormers, chimneys, turret/balcony/vigas/parapet as applicable) checked against NPS evidence.
