---
nrhp_ref: '94001534'
name: Phoenix Building and Loan House
state: arizona
county: maricopa
city: Phoenix
address: 1138--1140 E. Taylor St.
gers_id: db8a589e-a60d-42e7-a59b-b0d631dc6973
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.05725652
lat: 33.45411788
eave_height_m: 3.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001534.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001534.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001534
sculpt: sculpt.py
anchor:
  lon: -112.05725652
  lat: 33.45411788
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000000ff27a30a9035cc03e53f9e81eba40400ff27a30a9035cc07dee5fb422ba4040091b9e5ea9035cc07dee5fb422ba4040091b9e5ea9035cc0b81a7edc23ba4040c6dd205aab035cc0b81a7edc23ba4040c6dd205aab035cc0bbd001ee1eba4040a39410acaa035cc0bbd001ee1eba4040a39410acaa035cc04aa58e441eba4040fc9af6dea9035cc04aa58e441eba4040fc9af6dea9035cc03e53f9e81eba40400ff27a30a9035cc03e53f9e81eba4040
  bbox:
  - -112.0573335
  - 33.4540487
  - -112.0572015
  - 33.4542194
publishable: false
footprint_problem: too-big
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

# 94001534 — Phoenix Building and Loan House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

ca.1900 Colonial Revival, square 1-story wood frame, with additions 20x40ft, truncated hipped asphalt roof, clapboard, stone foundation, hip-roof entry porch four square posts, 2/2 double-hung windows flanking porch and sides, central entry two glazed doors, bellcast boxed eaves/frieze, pre-1930 rear/side shed additions.

## Match decision

Chosen GERS `db8a589e-a60d-42e7-a59b-b0d631dc6973` v1, score 33.4, dist 6.6 m,
area 210.4 m². identity_held: nearest 6.6m north of point (faces south), score 33.4 just below bar; footprint 210m2 includes additions, modelled documented 20x40ft overall
Anchor = footprint ring vertex-mean (-112.05725652, 33.45411788), never the NRHP point
(-112.05731426699998, 33.45399159500005). Model centre offset (1.60, -0.80) m in the uv frame;
model bbox kept within the footprint bbox (shrunk to documented dimensions where
the footprint is merged/replacement, flagged identity_held above).

## Model / stages / palette / heights

1. Massing: documented 7.6×12.2 m main range (u at 180°, front at +v),
   roof form per nomination, secondary ranges roofed with valleys at junctions,
   walls/roofs panelized ~1.5–1.8 m.
2. Openings/features: flat dark strip-panel openings (proud, trim backing,
   sub-panels ≤1.1 m) in dense rhythm on front, sides and rear; open colonnade
   porch where documented; no invented chimneys/dormers/signage.
3. Refinement: cornice/frieze band, documented chimneys/dormers only (chimney
   tops within total height), gable ventilators/vigas/balcony where documented.

Palette WALL [0.88, 0.85, 0.76, 1] texture `clapboard` (documented material colour, encoded
via `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)`),
ROOF [0.3, 0.28, 0.26, 1], ACCENT dark glass only [0.07, 0.09, 0.11, 1]. Flat roofs pale inset;
terracotta only where clay tile documented.
Heights eave 3.6 m / total 6.4 m from nomination dimensions/form and photo
proportion. Gaps/inference flagged in held_reason; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge largest discrepancy; identity caps stand): sides 5->3 regular 2/2 bays, rear 2, front pair flanking porch (0.85m); hip entry porch, truncated-hip cap, central glazed double entry as two leaves; identity cap stands.
   Sub-panels ≤1.1 m, no opening overlaps; wall colour retained via
   `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)`.

## Judge reviews

# Judge — 94001534 (az8-13 Maricopa, independent judge, did not sculpt)

Scores: 3.5/3/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Truncated hip and central glazed double entry/hip porch under-modelled; additions merged into long rectangle
footprintProblem: too-big

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3; identity caps applied.

## Critique (NPS Section 7 + Photos in cache-az8-13 vs candidate render; palette/wall colour encoded in sculpt.py/README)
Clapboard palette, hip massing and porch posts recognizable vs photo. Nearest 6.6m but score33.4 below bar and 210m2 footprint includes additions vs documented 20x40ft overall, identity cap. Bellcast boxed eaves/frieze and 2/2 windows flanking porch only generic.

## Regression / detail check
Stage-3 candidate vs stage-1/2 rounds: no stage-5 fix yet. Openings are flat dark strip/X-triangulated panels — regularity/bay rhythm checked against evidence; where denser or more irregular than documented sash/doors, openings capped. Silhouette details checked (porch/veranda, dormers, chimneys, ventilators, turret/dome/parapet/vigas/balcony as applicable); no invented signage, statues or spires found. Complexity without evidence noted above rather than rewarded.

## Re-judge (stage-5 candidate=rounds/stage-5.gltf vs cache-az8-13 NPS Section 7/Photos; wall colour encoded; regression vs stage-3)
Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Identity below bar (6.6m score33.4, 210m2 includes additions vs 20x40ft documented)
footprintProblem: too-big

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3; identity caps applied. Separate re-judge, not sculptor/judge/fixer.

Critique: Stage-5 thinned sides 5->3 regular 2/2 bays, front pair flanks hip porch, truncated-hip cap and glazed double entry clearer; clapboard palette retained. No regression vs stage-3. Form would approach pass, footprint identity caps it. Openings remain flat dark panels (X is render triangulation); judged on count/rhythm/regularity, not invented sash detail. No invented signage/statues/spires; silhouette details (porch/veranda, dormers, chimneys, turret/balcony/vigas/parapet as applicable) checked against NPS evidence.
