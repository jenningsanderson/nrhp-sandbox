---
nrhp_ref: '94001533'
name: Larson, C. A., House
state: arizona
county: maricopa
city: Phoenix
address: 710 S. 1st Ave.
gers_id: 7e5cc3cd-36da-4774-b467-483ffc0bf9ac
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.07537655
lat: 33.4408194
eave_height_m: 3.5
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001533.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001533.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001533
sculpt: sculpt.py
anchor:
  lon: -112.07537655
  lat: 33.4408194
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000f2b798fad4045cc0b1a94e626bb8404018f9abb6d1045cc0f36aca5f6bb840404d9940b6d1045cc0e027b3e66cb84040a038db37d2045cc0e027b3e66cb84040a038db37d2045cc04bd86d066eb840405df8c1f9d4045cc00917f2086eb84040f2b798fad4045cc0b1a94e626bb84040
  bbox:
  - -112.0754992
  - 33.4407768
  - -112.0752998
  - 33.440858
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94001533 — Larson, C. A., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1899 Colonial Revival/Queen Anne Cottage, L-shaped 1-story wood frame 25x35ft, hipped asphalt roof, stone foundation, cementitious shingle over weatherboard, veranda recessed under main roof on paired wood posts, 1/1 and 2/2 sash, off-center entry with transom, bellcast eaves, corbelled brick chimney, raised porch deck.

## Match decision

Chosen GERS `7e5cc3cd-36da-4774-b467-483ffc0bf9ac` v1, score 23.1, dist 16.9 m,
area 154.6 m². identity_held: assumptive nearest 16.9m west of point (faces east), score 23.1; footprint includes rear building, modelled documented 25x35ft house only
Anchor = footprint ring vertex-mean (-112.07537655, 33.44081940), never the NRHP point
(-112.07512062699999, 33.44085083700003). Model centre offset (-0.12, -0.57) m in the uv frame;
model bbox kept within the footprint bbox (shrunk to documented dimensions where
the footprint is merged/replacement, flagged identity_held above).

## Model / stages / palette / heights

1. Massing: documented 7.6×10.7 m main range (u at -90°, front at +v),
   roof form per nomination, secondary ranges roofed with valleys at junctions,
   walls/roofs panelized ~1.5–1.8 m.
2. Openings/features: flat dark strip-panel openings (proud, trim backing,
   sub-panels ≤1.1 m) in dense rhythm on front, sides and rear; open colonnade
   porch where documented; no invented chimneys/dormers/signage.
3. Refinement: cornice/frieze band, documented chimneys/dormers only (chimney
   tops within total height), gable ventilators/vigas/balcony where documented.

Palette WALL [0.7, 0.7, 0.66, 1] texture `clapboard` (documented material colour, encoded
via `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)`),
ROOF [0.3, 0.28, 0.26, 1], ACCENT dark glass only [0.07, 0.09, 0.11, 1]. Flat roofs pale inset;
terracotta only where clay tile documented.
Heights eave 3.5 m / total 6.6 m from nomination dimensions/form and photo
proportion. Gaps/inference flagged in held_reason; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge largest discrepancy; identity caps stand): openings regularized (front 1 + transom entry, sides 3/2, rear 2; 0.85m); recessed veranda paired-post row/beam and bellcast eave emphasized for L-plan recess; assumptive identity cap stands.
   Sub-panels ≤1.1 m, no opening overlaps; wall colour retained via
   `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)`.

## Judge reviews

# Judge — 94001533 (az8-13 Maricopa, independent judge, did not sculpt)

Scores: 3/2.5/3/3/2.5 = 2.80
Verdict: HELD
Largest discrepancy: L-shaped plan rendered as rectangle; recessed veranda/bellcast eaves weak
footprintProblem: too-big

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3; identity caps applied.

## Critique (NPS Section 7 + Photos in cache-az8-13 vs candidate render; palette/wall colour encoded in sculpt.py/README)
Hip roof, paired-post porch fragment, corbelled chimney and grey cementitious-shingle-over-weatherboard palette are directionally right. Assumptive nearest 16.9m score23.1, footprint includes rear building. 1/1 and 2/2 sash rhythm/transom entry not readable in dense X openings.

## Regression / detail check
Stage-3 candidate vs stage-1/2 rounds: no stage-5 fix yet. Openings are flat dark strip/X-triangulated panels — regularity/bay rhythm checked against evidence; where denser or more irregular than documented sash/doors, openings capped. Silhouette details checked (porch/veranda, dormers, chimneys, ventilators, turret/dome/parapet/vigas/balcony as applicable); no invented signage, statues or spires found. Complexity without evidence noted above rather than rewarded.

## Re-judge (stage-5 candidate=rounds/stage-5.gltf vs cache-az8-13 NPS Section 7/Photos; wall colour encoded; regression vs stage-3)
Final scores: 3/3/3/3/2.5 = 2.90
Verdict: HELD
Largest discrepancy: L-shaped plan still rendered as rectangle; assumptive identity 16.9m score23.1, footprint includes rear building
footprintProblem: too-big

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3; identity caps applied. Separate re-judge, not sculptor/judge/fixer.

Critique: Openings regularized and paired-post recessed veranda/bellcast eave emphasized vs stage-3, no bbox regression; grey cementitious-shingle/weatherboard palette retained. L-plan recess and sash/transom rhythm still weak. Identity cap stands. Openings remain flat dark panels (X is render triangulation); judged on count/rhythm/regularity, not invented sash detail. No invented signage/statues/spires; silhouette details (porch/veranda, dormers, chimneys, turret/balcony/vigas/parapet as applicable) checked against NPS evidence.
