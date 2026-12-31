---
nrhp_ref: '96000760'
name: Squaw Peak Inn
state: arizona
county: maricopa
city: Phoenix
address: 4425 E. Horseshoe Rd.
gers_id: ef31a42c-f0af-4d08-bba1-9761abcbd466
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.98435402
lat: 33.56541317
eave_height_m: 3.9
total_height_m: 4.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000760.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000760.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000760
sculpt: sculpt.py
anchor:
  lon: -111.98435402
  lat: 33.56541317
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000001137a79201ff5bc037a04a7265c8404016ac27a902ff5bc07944e0a359c8404095664ef2fefe5bc0df3d9bb058c84040b96ddfa3fefe5bc03c9688015cc84040ee0ad869fffe5bc0b33cb4345cc84040cb79104cfffe5bc0f49bd3765dc840403c1ee9c2fefe5bc01eed6e545dc8404048e3ab78fefe5bc0405bbd7960c840409bf57354fffe5bc0347ff1b160c84040365e1503fffe5bc0bb849e2864c84040182bc5e9fffe5bc06de7566364c840406b1217dbfffe5bc0ba980b0165c840401137a79201ff5bc037a04a7265c84040
  bbox:
  - -111.9845374
  - 33.5652066
  - -111.9842817
  - 33.5655959
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96000760 — Squaw Peak Inn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1938 Squaw Peak Inn/Ranch main house, Pueblo Revival stuccoed adobe, flat parapeted built-up roof, protruding vigas, steel casement windows, semi-enclosed courtyard, covered patios, fireplace/chimney; detached ca.1929 guest house also Pueblo Revival (not modelled).

## Match decision

Chosen GERS `ef31a42c-f0af-4d08-bba1-9761abcbd466` v1, score 23.2, dist 16.8 m,
area 725.3 m². identity_held: nearest 16.8m score 23.2, footprint 725m2 main-house complex; guest house (second contributing building, other candidate) not modelled, courtyard ranges shrunk within footprint
Anchor = footprint ring vertex-mean (-111.98435402, 33.56541317), never the NRHP point
(-111.98465842999997, 33.56557133300004). Model centre offset (-6.16, 9.62) m in the uv frame;
model bbox kept within the footprint bbox (shrunk to documented dimensions where
the footprint is merged/replacement, flagged identity_held above).

## Model / stages / palette / heights

1. Massing: documented 18.0×9.0 m main range (u at 0°, front at +v),
   roof form per nomination, secondary ranges roofed with valleys at junctions,
   walls/roofs panelized ~1.5–1.8 m.
2. Openings/features: flat dark strip-panel openings (proud, trim backing,
   sub-panels ≤1.1 m) in dense rhythm on front, sides and rear; open colonnade
   porch where documented; no invented chimneys/dormers/signage.
3. Refinement: cornice/frieze band, documented chimneys/dormers only (chimney
   tops within total height), gable ventilators/vigas/balcony where documented.

Palette WALL [0.78, 0.63, 0.46, 1] texture `stucco` (documented material colour, encoded
via `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)`),
ROOF [0.78, 0.76, 0.7, 1], ACCENT dark glass only [0.07, 0.09, 0.11, 1]. Flat roofs pale inset;
terracotta only where clay tile documented.
Heights eave 3.9 m / total 4.5 m from nomination dimensions/form and photo
proportion. Gaps/inference flagged in held_reason; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge largest discrepancy; identity caps stand): casements regularized (front/courtyard 4, sides 2; 0.85m); protruding viga beam ends front+courtyard, covered patio colonnade, semi-enclosed courtyard low wall with entry gap, guest house flagged not modelled; complex identity cap stands.
   Sub-panels ≤1.1 m, no opening overlaps; wall colour retained via
   `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)`.

## Judge reviews

# Judge — 96000760 (az8-13 Maricopa, independent judge, did not sculpt)

Scores: 3.5/3/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Protruding vigas, covered patios/semi-enclosed courtyard and guest house not legible/modelled
footprintProblem: complex

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3; identity caps applied.

## Critique (NPS Section 7 + Photos in cache-az8-13 vs candidate render; palette/wall colour encoded in sculpt.py/README)
Flat parapeted Pueblo Revival stuccoed-adobe ranges and courtyard massing directionally match; pale flat roofs correct. Nearest 16.8m score23.2, 725m2 main-house complex footprint, ranges shrunk within it. Steel casements/fireplace generic.

## Regression / detail check
Stage-3 candidate vs stage-1/2 rounds: no stage-5 fix yet. Openings are flat dark strip/X-triangulated panels — regularity/bay rhythm checked against evidence; where denser or more irregular than documented sash/doors, openings capped. Silhouette details checked (porch/veranda, dormers, chimneys, ventilators, turret/dome/parapet/vigas/balcony as applicable); no invented signage, statues or spires found. Complexity without evidence noted above rather than rewarded.

## Re-judge (stage-5 candidate=rounds/stage-5.gltf vs cache-az8-13 NPS Section 7/Photos; wall colour encoded; regression vs stage-3)
Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Complex 725m2 footprint score23.2; detached guest house not modelled
footprintProblem: complex

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3; identity caps applied. Separate re-judge, not sculptor/judge/fixer.

Critique: Casements regularized, protruding viga ends, covered-patio colonnade and semi-enclosed courtyard low wall with entry gap added vs stage-3; flat parapeted Pueblo Revival stuccoed-adobe ranges/pale roofs retained, no bbox regression. Guest house omission and complex identity cap stand. Openings remain flat dark panels (X is render triangulation); judged on count/rhythm/regularity, not invented sash detail. No invented signage/statues/spires; silhouette details (porch/veranda, dormers, chimneys, turret/balcony/vigas/parapet as applicable) checked against NPS evidence.
