---
nrhp_ref: '96001274'
name: Pratt, Charles H., House
state: arizona
county: maricopa
city: Phoenix
address: 4979 E. Camelback Rd.
gers_id: 7a2fc5f3-a5ef-4918-88bd-735da6c183fd
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.97320233
lat: 33.50558008
eave_height_m: 6.8
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001274.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001274.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001274
sculpt: sculpt.py
anchor:
  lon: -111.97320233
  lat: 33.50558008
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000006325e65949fe5bc004594fadbec04040e6cfb7054bfe5bc018946934b9c04040a4face2f4afe5bc0016c4084b8c040407b336abe4afe5bc03dd2e0b6b6c040403387a4164afe5bc0971de21fb6c04040a4e029e44afe5bc0aaf06778b3c04040ac1f9be447fe5bc02e3718eab0c0404094f7713447fe5bc05796e82cb3c040406a300dc347fe5bc08cd7bcaab3c04040828c800a47fe5bc026aab706b6c04040c91ea16648fe5bc07313b534b7c0404000ae64c746fe5bc07cf1457bbcc040406325e65949fe5bc004594fadbec04040
  bbox:
  - -111.973329
  - 33.505399
  - -111.97307
  - 33.505819
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 4.0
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

# 96001274 — Pratt, Charles H., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Charles H. Pratt House, one- and two-story Monterey Revival L-plan, 18-inch brick walls painted stucco, Spanish clay-tile gable roofs open timbered eaves, two-story gable front with central wrought-iron balcony and offset recessed entry, large hooded chimney at front wall of one-story ell, regular 6/6, 4/4, 2/2 double-hung and small casement windows, enclosed rear courtyard.

## Match decision

Chosen GERS `7a2fc5f3-a5ef-4918-88bd-735da6c183fd` v2, score 23.3, dist 16.7 m,
area 665.7 m². identity_held: rejected 18m2 nearest shed; chosen 666m2 merged house/garage footprint 16.7m score 23.3, shrunk to documented L-plan house within footprint, garage/workshop not modelled
Anchor = footprint ring vertex-mean (-111.97320233, 33.50558008), never the NRHP point
(-111.97289118399999, 33.505731757000035). Model centre offset (5.93, 9.22) m in the uv frame;
model bbox kept within the footprint bbox (shrunk to documented dimensions where
the footprint is merged/replacement, flagged identity_held above).

## Model / stages / palette / heights

1. Massing: documented 12.0×9.0 m main range (u at 0°, front at +v),
   roof form per nomination, secondary ranges roofed with valleys at junctions,
   walls/roofs panelized ~1.5–1.8 m.
2. Openings/features: flat dark strip-panel openings (proud, trim backing,
   sub-panels ≤1.1 m) in dense rhythm on front, sides and rear; open colonnade
   porch where documented; no invented chimneys/dormers/signage.
3. Refinement: cornice/frieze band, documented chimneys/dormers only (chimney
   tops within total height), gable ventilators/vigas/balcony where documented.

Palette WALL [0.88, 0.83, 0.72, 1] texture `stucco` (documented material colour, encoded
via `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)`),
ROOF [0.62, 0.32, 0.2, 1], ACCENT dark glass only [0.07, 0.09, 0.11, 1]. Flat roofs pale inset;
terracotta only where clay tile documented.
Heights eave 6.8 m / total 9.2 m from nomination dimensions/form and photo
proportion. Gaps/inference flagged in held_reason; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge largest discrepancy; identity caps stand): dense grid regularized to regular sash pairs front/sides, 3 rear/floor (0.85m, balcony/entry clear); central wrought-iron balcony enlarged with side rails + door, offset recessed entry vestibule, large hooded chimney at ell front wall with hood cap, timbered eaves; merged identity cap stands.
   Sub-panels ≤1.1 m, no opening overlaps; wall colour retained via
   `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)`.

## Judge reviews

# Judge — 96001274 (az8-13 Maricopa, independent judge, did not sculpt)

Scores: 3.5/2.5/2.5/4/2.5 = 3.00
Verdict: HELD
Largest discrepancy: Central wrought-iron balcony, offset recessed entry and large hooded front chimney missing; dense 2-story window grid invented
footprintProblem: merged

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3; identity caps applied.

## Critique (NPS Section 7 + Photos in cache-az8-13 vs candidate render; palette/wall colour encoded in sculpt.py/README)
L-plan Monterey Revival mass, painted-stucco walls and Spanish clay-tile terracotta gable roofs are right. Chosen 666m2 merged house/garage footprint 16.7m score23.3, shrunk to house, garage/workshop omitted. Regular 6/6,4/4,2/2 windows not readable.

## Regression / detail check
Stage-3 candidate vs stage-1/2 rounds: no stage-5 fix yet. Openings are flat dark strip/X-triangulated panels — regularity/bay rhythm checked against evidence; where denser or more irregular than documented sash/doors, openings capped. Silhouette details checked (porch/veranda, dormers, chimneys, ventilators, turret/dome/parapet/vigas/balcony as applicable); no invented signage, statues or spires found. Complexity without evidence noted above rather than rewarded.

## Re-judge (stage-5 candidate=rounds/stage-5.gltf vs cache-az8-13 NPS Section 7/Photos; wall colour encoded; regression vs stage-3)
Final scores: 3.5/3.5/3/4/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Merged 666m2 house/garage footprint 16.7m score23.3; garage/workshop omitted, hooded chimney/balcony still weak
footprintProblem: merged

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3; identity caps applied. Separate re-judge, not sculptor/judge/fixer.

Critique: Dense grid regularized to regular sash pairs, central wrought-iron balcony enlarged with rails/door, offset recessed entry and hooded chimney added vs stage-3; L-plan Monterey Revival painted-stucco/Spanish clay-tile palette retained. Balcony/chimney hood not yet legible at photo scale. Merged identity cap stands. Openings remain flat dark panels (X is render triangulation); judged on count/rhythm/regularity, not invented sash detail. No invented signage/statues/spires; silhouette details (porch/veranda, dormers, chimneys, turret/balcony/vigas/parapet as applicable) checked against NPS evidence.
