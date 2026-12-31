---
nrhp_ref: '96000040'
name: Laveen School Auditorium
state: arizona
county: maricopa
city: Laveen
address: 5001 W. Dobbins Rd.
gers_id: 295039c6-d92b-4644-9090-af41c0e51fb5
overture_version: 3
status: finished
held_reason: null
lon: -112.16824405
lat: 33.36251843
eave_height_m: 4.8
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000040.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000040.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000040
sculpt: sculpt.py
anchor:
  lon: -112.16824405
  lat: 33.36251843
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004f6e2585c30a5cc082b5204a6aae40400010c182c50a5cc03bc1a3326aae4040dcac0b89c50a5cc068fc0cb963ae4040f553d279c30a5cc0f1b105ce63ae40404f6e2585c30a5cc082b5204a6aae4040
  bbox:
  - -112.1683066
  - 33.3624183
  - -112.1681809
  - 33.3626187
publishable: true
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
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96000040 — Laveen School Auditorium

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1940 Laveen School Auditorium, adobe with stucco walls, concrete foundation, wood-shingle roof with asphalt over, tall auditorium volume, main entrance with inconspicuous hipped-gable porch roof on campus elevation, replacement solid doors at ends, wooden/metal casement windows, basement casements, flue/chimney in photo.

## Match decision

Chosen GERS `295039c6-d92b-4644-9090-af41c0e51fb5` v3, score 64.3, dist 0.7 m,
area 251.2 m². named footprint score 64.3; entrance orientation inferred from photo/campus elevation
Anchor = footprint ring vertex-mean (-112.16824405, 33.36251843), never the NRHP point
(-112.16820468699996, 33.36262455600007). Model centre offset (0.22, -0.77) m in the uv frame;
model bbox kept within the footprint bbox (shrunk to documented dimensions where
the footprint is merged/replacement, flagged identity_held above).

## Model / stages / palette / heights

1. Massing: documented 10.6×19.0 m main range (u at 0°, front at +v),
   roof form per nomination, secondary ranges roofed with valleys at junctions,
   walls/roofs panelized ~1.5–1.8 m.
2. Openings/features: flat dark strip-panel openings (proud, trim backing,
   sub-panels ≤1.1 m) in dense rhythm on front, sides and rear; open colonnade
   porch where documented; no invented chimneys/dormers/signage.
3. Refinement: cornice/frieze band, documented chimneys/dormers only (chimney
   tops within total height), gable ventilators/vigas/balcony where documented.

Palette WALL [0.78, 0.63, 0.46, 1] texture `stucco` (documented material colour, encoded
via `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)`),
ROOF [0.42, 0.4, 0.38, 1], ACCENT dark glass only [0.07, 0.09, 0.11, 1]. Flat roofs pale inset;
terracotta only where clay tile documented.
Heights eave 4.8 m / total 7.4 m from nomination dimensions/form and photo
proportion. Gaps/inference flagged in held_reason; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge largest discrepancy; identity caps stand): auditorium casements 4 tall bays/side + basement casements, ends 2 each (0.85/0.75m); hipped-gable entrance porch, four eyebrow dormers, volume band; complex cap stands.
   Sub-panels ≤1.1 m, no opening overlaps; wall colour retained via
   `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)`.

## Judge reviews

# Judge — 96000040 (az8-13 Maricopa, independent judge, did not sculpt)

Scores: 3.5/3/3/3.5/3.5 = 3.30
Verdict: HELD
Largest discrepancy: Hipped-gable entrance porch and casement/basement window rhythm weak; tall auditorium volume reads as plain long shed
footprintProblem: complex

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3; identity caps applied.

## Critique (NPS Section 7 + Photos in cache-az8-13 vs candidate render; palette/wall colour encoded in sculpt.py/README)
Named footprint score64.3, adobe/stucco tan walls, shingle/asphalt gable roof and photo chimney present. Model 10.6x19m within 251m2 footprint. Replacement end doors and wooden/metal casements generic X panels; entrance orientation inferred.

## Regression / detail check
Stage-3 candidate vs stage-1/2 rounds: no stage-5 fix yet. Openings are flat dark strip/X-triangulated panels — regularity/bay rhythm checked against evidence; where denser or more irregular than documented sash/doors, openings capped. Silhouette details checked (porch/veranda, dormers, chimneys, ventilators, turret/dome/parapet/vigas/balcony as applicable); no invented signage, statues or spires found. Complexity without evidence noted above rather than rewarded.

## Re-judge (stage-5 candidate=rounds/stage-5.gltf vs cache-az8-13 NPS Section 7/Photos; wall colour encoded; regression vs stage-3)
Final scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Tall auditorium volume still plain; entrance orientation inferred
footprintProblem: complex

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3; identity caps applied. Separate re-judge, not sculptor/judge/fixer.

Critique: Stage-5 adds documented four hipped eyebrow dormers, hipped-gable entrance porch, 4 tall casement bays/side + basement casements and regular ends; adobe/stucco tan walls, shingle/asphalt roof and chimney retained. No regression vs stage-3, openings sparser/more regular. Named footprint score64.3, model within 251m2 footprint; complex (campus) noted but footprint fit 3.5. Meets pass bar mean>=3.5, none<3, footprint>=3. Openings remain flat dark panels (X is render triangulation); judged on count/rhythm/regularity, not invented sash detail. No invented signage/statues/spires; silhouette details (porch/veranda, dormers, chimneys, turret/balcony/vigas/parapet as applicable) checked against NPS evidence.
