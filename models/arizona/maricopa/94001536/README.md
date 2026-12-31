---
nrhp_ref: '94001536'
name: Skinner, E. W., House
state: arizona
county: maricopa
city: Phoenix
address: 917 E. Roosevelt St.
gers_id: 1564ca4c-972f-4460-8b26-099184943a84
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.0614986
lat: 33.458491
eave_height_m: 3.5
total_height_m: 6.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001536.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001536.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001536
sculpt: sculpt.py
anchor:
  lon: -112.0614986
  lat: 33.458491
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e4935f50f0035cc048fb1f60adba4040154c46dfee035cc048fb1f60adba4040154c46dfee035cc05d876a4ab2ba4040e4935f50f0035cc05d876a4ab2ba4040e4935f50f0035cc048fb1f60adba4040
  bbox:
  - -112.0615426
  - 33.458416
  - -112.0614546
  - 33.458566
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94001536 — Skinner, E. W., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

ca.1898 Colonial Revival, square 1-story brick 20x30ft overall, truncated hipped asphalt roof with gabled dormer, brick sheathed stucco ca.1930, stone foundation, shed-roof veranda square posts on later low brick walls, segmental-arch 1-lite double-hung windows, two off-center glazed entries, boxed eaves, rear shed addition.

## Match decision

Chosen GERS `1564ca4c-972f-4460-8b26-099184943a84` v1, score 30.4, dist 9.6 m,
area 135.5 m². identity_held: nearest 9.6m, score 30.4, similar neighbour east; footprint depth includes rear addition, modelled documented 20x30ft + rear shed range
Anchor = footprint ring vertex-mean (-112.06149860, 33.45849100), never the NRHP point
(-112.06135098399994, 33.458556875000056). Model centre offset (0.69, 1.39) m in the uv frame;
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

Palette WALL [0.84, 0.76, 0.6, 1] texture `stucco` (documented material colour, encoded
via `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)`),
ROOF [0.3, 0.28, 0.26, 1], ACCENT dark glass only [0.07, 0.09, 0.11, 1]. Flat roofs pale inset;
terracotta only where clay tile documented.
Heights eave 3.5 m / total 6.5 m from nomination dimensions/form and photo
proportion. Gaps/inference flagged in held_reason; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge largest discrepancy; identity caps stand): front 1 segmental-arch window + two off-center entries (no overlap), sides/rear 2 each 0.85m; dormer enlarged/forward, shed veranda square posts on low brick wall; identity cap stands.
   Sub-panels ≤1.1 m, no opening overlaps; wall colour retained via
   `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)`.

## Judge reviews

# Judge — 94001536 (az8-13 Maricopa, independent judge, did not sculpt)

Scores: 3/2.5/2.5/3.5/2.5 = 2.80
Verdict: HELD
Largest discrepancy: Shed-roof veranda on square posts/low brick walls missing and rear shed roofs fragment/float at left; gabled dormer barely legible
footprintProblem: too-big

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3; identity caps applied.

## Critique (NPS Section 7 + Photos in cache-az8-13 vs candidate render; palette/wall colour encoded in sculpt.py/README)
Truncated-hip intent, stucco-over-brick tan palette and asphalt roof match. Nearest 9.6m score30.4 with similar neighbour east; footprint depth includes rear addition. Segmental-arch windows and two off-center glazed entries not readable.

## Regression / detail check
Stage-3 candidate vs stage-1/2 rounds: no stage-5 fix yet. Openings are flat dark strip/X-triangulated panels — regularity/bay rhythm checked against evidence; where denser or more irregular than documented sash/doors, openings capped. Silhouette details checked (porch/veranda, dormers, chimneys, ventilators, turret/dome/parapet/vigas/balcony as applicable); no invented signage, statues or spires found. Complexity without evidence noted above rather than rewarded.

## Re-judge (stage-5 candidate=rounds/stage-5.gltf vs cache-az8-13 NPS Section 7/Photos; wall colour encoded; regression vs stage-3)
Final scores: 3/3/3/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: Shed veranda/rear shed roofs still fragment/float; identity 9.6m score30.4 with similar neighbour, footprint includes rear addition
footprintProblem: too-big

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3; identity caps applied. Separate re-judge, not sculptor/judge/fixer.

Critique: Openings regularized (front window + two off-center entries, sides/rear pairs) and dormer enlarged vs stage-3; stucco-over-brick tan/asphalt palette retained. Veranda square posts on low brick wall still barely legible in render. Identity cap stands. Openings remain flat dark panels (X is render triangulation); judged on count/rhythm/regularity, not invented sash detail. No invented signage/statues/spires; silhouette details (porch/veranda, dormers, chimneys, turret/balcony/vigas/parapet as applicable) checked against NPS evidence.
