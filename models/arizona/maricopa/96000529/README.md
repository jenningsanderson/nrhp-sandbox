---
nrhp_ref: '96000529'
name: Nohlechek, Rhoda, House
state: arizona
county: maricopa
city: Wenden
address: Jct. of 2nd St. and Date Ave., NW corner
gers_id: ae3a7148-31ef-4cdb-8fe5-4d6150702c6f
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -113.54157722
lat: 33.82348338
eave_height_m: 3.0
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000529.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000529.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000529
sculpt: sculpt.py
anchor:
  lon: -113.54157722
  lat: 33.82348338
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000050f5752aaa625cc0f442f0ae69e9404056702eb4a9625cc0f4763a4668e9404002e5000baa625cc0e3dd36f867e94040321015f4a8625cc05b069ca564e940403f373465a7625cc0f091280f66e940403e31fcf1a8625cc0e175a2c96ae9404050f5752aaa625cc0f442f0ae69e94040
  bbox:
  - -113.5416361
  - 33.823384
  - -113.541467
  - 33.8235714
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 2.5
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

# 96000529 — Nohlechek, Rhoda, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1911/1914 Nohlechek House, single-story rectangular 20x30ft straight gable galvanized-steel roof, original wood plank portion plus 1914 granite-rock-and-concrete addition, wood/concrete foundation; two-stall wagon barn and smokehouse also on property (not modelled).

## Match decision

Chosen GERS `ae3a7148-31ef-4cdb-8fe5-4d6150702c6f` v4, score 26.3, dist 13.7 m,
area 170.3 m². identity_held: nearest 13.7m score 26.3, footprint 170m2 likely house+barn merged; modelled documented 20x30ft house only, barn/smokehouse flagged not modelled; Wenden is La Paz County in nomination but assigned Maricopa slug
Anchor = footprint ring vertex-mean (-113.54157722, 33.82348338), never the NRHP point
(-113.54170199199996, 33.82333900000003). Model centre offset (-2.05, -6.09) m in the uv frame;
model bbox kept within the footprint bbox (shrunk to documented dimensions where
the footprint is merged/replacement, flagged identity_held above).

## Model / stages / palette / heights

1. Massing: documented 6.1×9.1 m main range (u at 0°, front at +v),
   roof form per nomination, secondary ranges roofed with valleys at junctions,
   walls/roofs panelized ~1.5–1.8 m.
2. Openings/features: flat dark strip-panel openings (proud, trim backing,
   sub-panels ≤1.1 m) in dense rhythm on front, sides and rear; open colonnade
   porch where documented; no invented chimneys/dormers/signage.
3. Refinement: cornice/frieze band, documented chimneys/dormers only (chimney
   tops within total height), gable ventilators/vigas/balcony where documented.

Palette WALL [0.72, 0.62, 0.48, 1] texture `clapboard` (documented material colour, encoded
via `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)`),
ROOF [0.6, 0.63, 0.64, 1], ACCENT dark glass only [0.07, 0.09, 0.11, 1]. Flat roofs pale inset;
terracotta only where clay tile documented.
Heights eave 3.0 m / total 5.4 m from nomination dimensions/form and photo
proportion. Gaps/inference flagged in held_reason; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge largest discrepancy; identity caps stand): openings 2 regular bays/elevation (0.80m); rear granite-rock-and-concrete portion distinguished with dark stone panels + block joints vs wood-plank front; barn/smokehouse omitted/flagged, merged identity cap stands.
   Sub-panels ≤1.1 m, no opening overlaps; wall colour retained via
   `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)`.

## Judge reviews

# Judge — 96000529 (az8-13 Maricopa, independent judge, did not sculpt)

Scores: 3.5/2.5/2.5/3/2.5 = 2.80
Verdict: HELD
Largest discrepancy: 1914 granite-rock-and-concrete addition not distinguished from wood plank portion; barn/smokehouse omitted
footprintProblem: merged

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3; identity caps applied.

## Critique (NPS Section 7 + Photos in cache-az8-13 vs candidate render; palette/wall colour encoded in sculpt.py/README)
Straight gable galvanized-steel roof and 20x30ft rectangular house match. Nearest 13.7m score26.3, 170m2 footprint likely house+barn merged. Single tan clapboard palette loses the two-material construction that is the identity. Wenden/La Paz vs Maricopa slug flagged in README.

## Regression / detail check
Stage-3 candidate vs stage-1/2 rounds: no stage-5 fix yet. Openings are flat dark strip/X-triangulated panels — regularity/bay rhythm checked against evidence; where denser or more irregular than documented sash/doors, openings capped. Silhouette details checked (porch/veranda, dormers, chimneys, ventilators, turret/dome/parapet/vigas/balcony as applicable); no invented signage, statues or spires found. Complexity without evidence noted above rather than rewarded.

## Re-judge (stage-5 candidate=rounds/stage-5.gltf vs cache-az8-13 NPS Section 7/Photos; wall colour encoded; regression vs stage-3)
Final scores: 3.5/3/3/2.5/2.5 = 2.90
Verdict: HELD
Largest discrepancy: Merged 170m2 footprint likely house+barn, identity 13.7m score26.3; barn/smokehouse omitted
footprintProblem: merged

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3; identity caps applied. Separate re-judge, not sculptor/judge/fixer.

Critique: Openings regularized to 2 bays/elevation and granite-rock-and-concrete portion now distinguished, but stone panels render near-black and overwhelm the wood-plank portion — materials regression vs stage-3 tan palette. Straight gable galvanized roof/20x30ft form retained. Merged identity cap stands. Openings remain flat dark panels (X is render triangulation); judged on count/rhythm/regularity, not invented sash detail. No invented signage/statues/spires; silhouette details (porch/veranda, dormers, chimneys, turret/balcony/vigas/parapet as applicable) checked against NPS evidence.
