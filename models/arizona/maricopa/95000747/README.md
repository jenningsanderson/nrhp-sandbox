---
nrhp_ref: '95000747'
name: Civil Engineering Maintenance Shop
state: arizona
county: maricopa
city: Mesa
address: Jct. of 11th and A Sts., NE corner, Williams AFB
gers_id: 41b49acd-fbba-4001-8a35-1d5da521e9d0
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.67984976
lat: 33.30411799
eave_height_m: 4.2
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000747.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000747.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000747
sculpt: sculpt.py
anchor:
  lon: -111.67984976
  lat: 33.30411799
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000042b0aa5e7eeb5bc0f65a75c2f0a640404856d9d27eeb5bc0c8d11c59f9a64040cf02a3818eeb5bc0f3e670adf6a640409f39eb538eeb5bc051c3126ae1a640400d6fd6e07deb5bc06f66f4a3e1a64040a861aefb7deb5bc005638e2feba64040d1da238a7feb5bc04c29f922eba640408354e5d67feb5bc097f6178bf0a6404042b0aa5e7eeb5bc0f65a75c2f0a64040
  bbox:
  - -111.6805729
  - 33.3037541
  - -111.679558
  - 33.3044845
publishable: false
footprint_problem: wrong-building
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95000747 — Civil Engineering Maintenance Shop

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1941 Civil Engineering Maintenance Shop S-735, rectangular 1-story wood 50x300ft, concrete foundation, wood shiplap, gable asphalt-shingle main roof, intersecting gable corrugated-metal addition from north wall near centre, 8/8 double-hung windows evenly spaced north/south, numerous south doors.

## Match decision

Chosen GERS `41b49acd-fbba-4001-8a35-1d5da521e9d0` v1, score 90.0, dist 0.0 m,
area 6830.9 m². identity_held: point-in-footprint is 6831m2 Interdisciplinary Science and Technology Building 12 (replacement/merged); shrunk to documented 50x300ft shop + north intersecting-gable addition within footprint bbox
Anchor = footprint ring vertex-mean (-111.67984976, 33.30411799), never the NRHP point
(-111.67987332199999, 33.30402511200003). Model centre offset (-17.21, -5.65) m in the uv frame;
model bbox kept within the footprint bbox (shrunk to documented dimensions where
the footprint is merged/replacement, flagged identity_held above).

## Model / stages / palette / heights

1. Massing: documented 88.0×15.2 m main range (u at 0°, front at +v),
   roof form per nomination, secondary ranges roofed with valleys at junctions,
   walls/roofs panelized ~1.5–1.8 m.
2. Openings/features: flat dark strip-panel openings (proud, trim backing,
   sub-panels ≤1.1 m) in dense rhythm on front, sides and rear; open colonnade
   porch where documented; no invented chimneys/dormers/signage.
3. Refinement: cornice/frieze band, documented chimneys/dormers only (chimney
   tops within total height), gable ventilators/vigas/balcony where documented.

Palette WALL [0.76, 0.7, 0.58, 1] texture `clapboard` (documented material colour, encoded
via `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)`),
ROOF [0.3, 0.28, 0.26, 1], ACCENT dark glass only [0.07, 0.09, 0.11, 1]. Flat roofs pale inset;
terracotta only where clay tile documented.
Heights eave 4.2 m / total 7.4 m from nomination dimensions/form and photo
proportion. Gaps/inference flagged in held_reason; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge largest discrepancy; identity caps stand): long elevations regularized to even 8/8 sash rhythm at wider spacing, end walls 3 each, south doors spaced clear of windows; north intersecting-gable addition emphasized; wrong-building/replacement footprint cap stands.
   Sub-panels ≤1.1 m, no opening overlaps; wall colour retained via
   `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)`.

## Judge reviews

# Judge — 95000747 (az8-13 Maricopa, independent judge, did not sculpt)

Scores: 4/3/3/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: Point-in footprint is 6831m2 replacement Interdisciplinary Science and Technology Building 12, not the 50x300ft shop
footprintProblem: wrong-building

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3; identity caps applied.

## Critique (NPS Section 7 + Photos in cache-az8-13 vs candidate render; palette/wall colour encoded in sculpt.py/README)
Long gable shiplap shop with small north intersecting-gable addition and even window/door rhythm matches documented form, but it is shrunk/placed inside a replacement/merged footprint, so footprint identity fails. 8/8 sash and numerous south doors genericised.

## Regression / detail check
Stage-3 candidate vs stage-1/2 rounds: no stage-5 fix yet. Openings are flat dark strip/X-triangulated panels — regularity/bay rhythm checked against evidence; where denser or more irregular than documented sash/doors, openings capped. Silhouette details checked (porch/veranda, dormers, chimneys, ventilators, turret/dome/parapet/vigas/balcony as applicable); no invented signage, statues or spires found. Complexity without evidence noted above rather than rewarded.

## Re-judge (stage-5 candidate=rounds/stage-5.gltf vs cache-az8-13 NPS Section 7/Photos; wall colour encoded; regression vs stage-3)
Final scores: 4/3.5/3/3.5/2 = 3.20
Verdict: HELD
Largest discrepancy: Point-in footprint is 6831m2 replacement Interdisciplinary Science and Technology Building 12, not the 50x300ft shop
footprintProblem: wrong-building

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3; identity caps applied. Separate re-judge, not sculptor/judge/fixer.

Critique: Long elevations regularized to even sash rhythm, end walls thinned, south doors spaced, north intersecting-gable addition emphasized; shiplap/gable form matches documented shop. No regression vs stage-3 (verts down). Wrong-building/replacement footprint cap stands. Openings remain flat dark panels (X is render triangulation); judged on count/rhythm/regularity, not invented sash detail. No invented signage/statues/spires; silhouette details (porch/veranda, dormers, chimneys, turret/balcony/vigas/parapet as applicable) checked against NPS evidence.
