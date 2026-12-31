---
nrhp_ref: '95001082'
name: Sirrine House
state: arizona
county: maricopa
city: Mesa
address: 160 N. Center St.
gers_id: ccb4c5c9-5108-41bd-81fb-169efede02a9
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.832466
lat: 33.41973875
eave_height_m: 4.5
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001082.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001082.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001082
sculpt: sculpt.py
anchor:
  lon: -111.832466
  lat: 33.41973875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a1bfd02346f55bc007431d56b8b5404041b7973446f55bc07c0bebc6bbb5404076c4211b48f55bc00b98c0adbbb54040d5cc5a0a48f55bc0c5538f34b8b54040a1bfd02346f55bc007431d56b8b54040
  bbox:
  - -111.832526
  - 33.419684
  - -111.832406
  - 33.419793
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95001082 — Sirrine House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1896 Sirrine House, 1-story brick Queen Anne T-plan, 14ft ceilings, large wooden encircling veranda on posts with balusters/lattice base, cross-gable wood-shingle roof, three brick chimneys, arched brick lintels, transoms over doors, porthole gable ventilators, diagonal/fish-scale gable shingles, 1/1 sash.

## Match decision

Chosen GERS `ccb4c5c9-5108-41bd-81fb-169efede02a9` v1, score 18.5, dist 21.5 m,
area 125.8 m². identity_held: rejected Mesa Convention Center road-name candidates 217-224m away; chosen nearest 126m2 footprint 21.5m north, score 18.5, size fits house+encircling veranda
Anchor = footprint ring vertex-mean (-111.83246600, 33.41973875), never the NRHP point
(-111.83242800399995, 33.419492958000035). Model centre offset (0.03, -1.00) m in the uv frame;
model bbox kept within the footprint bbox (shrunk to documented dimensions where
the footprint is merged/replacement, flagged identity_held above).

## Model / stages / palette / heights

1. Massing: documented 8.0×9.0 m main range (u at -90°, front at +v),
   roof form per nomination, secondary ranges roofed with valleys at junctions,
   walls/roofs panelized ~1.5–1.8 m.
2. Openings/features: flat dark strip-panel openings (proud, trim backing,
   sub-panels ≤1.1 m) in dense rhythm on front, sides and rear; open colonnade
   porch where documented; no invented chimneys/dormers/signage.
3. Refinement: cornice/frieze band, documented chimneys/dormers only (chimney
   tops within total height), gable ventilators/vigas/balcony where documented.

Palette WALL [0.52, 0.26, 0.18, 1] texture `brick` (documented material colour, encoded
via `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)`),
ROOF [0.44, 0.33, 0.23, 1], ACCENT dark glass only [0.07, 0.09, 0.11, 1]. Flat roofs pale inset;
terracotta only where clay tile documented.
Heights eave 4.5 m / total 7.6 m from nomination dimensions/form and photo
proportion. Gaps/inference flagged in held_reason; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge largest discrepancy; identity caps stand): tall 1/1 regularized (front pair, sides/rear 2 each, 0.85m); encircling veranda baluster rail/lattice, transom/lintel course, three chimneys/porthole retained; assumptive identity cap stands.
   Sub-panels ≤1.1 m, no opening overlaps; wall colour retained via
   `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)`.

## Judge reviews

# Judge — 95001082 (az8-13 Maricopa, independent judge, did not sculpt)

Scores: 4/3/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Identity assumptive: nearest 126m2 footprint 21.5m north score18.5
footprintProblem: too-big

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3; identity caps applied.

## Critique (NPS Section 7 + Photos in cache-az8-13 vs candidate render; palette/wall colour encoded in sculpt.py/README)
Encircling veranda on posts, cross-gable wood-shingle roof, three chimneys, porthole ventilator and brick palette strongly match Sirrine photo. Balusters/lattice, arched lintels/transoms and fish-scale shingles generic. Form would pass, footprint identity caps it.

## Regression / detail check
Stage-3 candidate vs stage-1/2 rounds: no stage-5 fix yet. Openings are flat dark strip/X-triangulated panels — regularity/bay rhythm checked against evidence; where denser or more irregular than documented sash/doors, openings capped. Silhouette details checked (porch/veranda, dormers, chimneys, ventilators, turret/dome/parapet/vigas/balcony as applicable); no invented signage, statues or spires found. Complexity without evidence noted above rather than rewarded.

## Re-judge (stage-5 candidate=rounds/stage-5.gltf vs cache-az8-13 NPS Section 7/Photos; wall colour encoded; regression vs stage-3)
Final scores: 4/3.5/3.5/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: Identity assumptive: nearest 126m2 footprint 21.5m north score18.5
footprintProblem: too-big

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3; identity caps applied. Separate re-judge, not sculptor/judge/fixer.

Critique: Tall 1/1 regularized, encircling veranda baluster rail/lattice and transom/lintel course added, three chimneys/porthole retained; brick/wood-shingle palette matches Sirrine photo. No regression vs stage-3. Form would pass, footprint identity caps it. Openings remain flat dark panels (X is render triangulation); judged on count/rhythm/regularity, not invented sash detail. No invented signage/statues/spires; silhouette details (porch/veranda, dormers, chimneys, turret/balcony/vigas/parapet as applicable) checked against NPS evidence.
