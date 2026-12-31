---
nrhp_ref: 04000684
name: Barbeau House
state: kansas
county: norton
city: Lenora
address: 210 E. Washington Ave.
gers_id: 3f8bb9c8-eeaa-4544-9748-7b904565793a
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -100.00039546666666
lat: 39.61079363333334
eave_height_m: 7.0
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000684.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000684.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000684
sculpt: sculpt.py
anchor:
  lon: -100.00039546666666
  lat: 39.61079363333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000f22b312a040059c03cf4ddad2cce4340f22b312a040059c064c33f1130ce4340d3061676070059c064c33f1130ce4340d3061676070059c0b3f0f5b52ece4340081ad8cf070059c0b3f0f5b52ece4340081ad8cf070059c03cf4ddad2cce4340f22b312a040059c03cf4ddad2cce4340
  bbox:
  - -100.0004768
  - 39.6107385
  - -100.0002542
  - 39.6108419
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04000684 — Barbeau House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

c.1902 2.5-story frame Queen Anne, lap siding, limestone/concrete foundation, stated 78x46ft overall incl porches, SW turret triangular base to quadrilateral upper with 18ft six-sided cone, fish-scale shingle band at 2nd floor, steep hip roof intersected by dominant gables (south center bay gable with diamond lattice/sunburst, west formal-entry gable porch spindlework), full-length south porch wrapping projecting bay, west+east porches, 3 red brick chimneys, double-hung windows. Photos 1,3,5 viewed (south/north/east).

## Match decision

Chosen 3f8bb9c8 210.9m2 19.1x11.4m L-shaped, dist2.5 score37.5 margin24.3, height5.3 (ML, understates). Footprint smaller than stated 23.8x14.0m overall - porches excluded/ML shrink; identity confident.
Chosen GERS `3f8bb9c8-eeaa-4544-9748-7b904565793a` v4, score 37.5, dist 2.5 m,
area 210.9 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-100.00039546666666, 39.61079363333334), never the NRHP point [-100.00022555699996, 39.610808795000025].

## Model / stages / palette / heights

1. Massing: footprint-rooted block U -6.98..12.12 × V -6.09..5.34 m (u at 0°), roof/tower per nomination.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands, chimneys, porch/tower/steps/signage bands as documented; lettering not modelled.

Heights eave 7.0 m / total 12.6 m from nomination/photo proportion.
Palette wall [0.8, 0.77, 0.68, 1], roof [0.32, 0.3, 0.3, 1], accent [0.24, 0.22, 0.2, 1], texture siding.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos sufficient (photo PDF placeholder noted where applicable).

## Judge reviews

# Judge — 04000684 Barbeau House (independent judge, stage-3 candidate)

Scores: 3/3/3/3/3 = 3.0
Verdict: HELD
Largest discrepancy: The roof is a plain steep hip with two small dormers, but Section 7/photos show a steeply pitched hip intersected by five dominant gables (south centre-bay gable with diamond lattice/sunburst, west formal-entry gable, etc.) — the gabled Queen Anne silhouette is largely missing.
footprintProblem: too-small

Evidence checked: Section 7 (c.1902 2.5-story frame Queen Anne, lap siding, limestone/concrete foundation, 78x46 ft overall including porches, SW turret triangular base to quadrilateral upper with 18 ft six-sided cone, fish-scale shingle band at second floor, full-length south porch wrapping a projecting bay, west formal-entry gable porch with spindlework, east porch, three red brick chimneys, long slender/double-hung windows) and Photos 1/3/5 (south, north/east); render of candidate.gltf.

Critique: SW turret with six-sided cone, south full-length porch with columns/rail, west porch, projecting south bay, fish-scale band level and three chimneys are all present and the south orientation is correct. Weaknesses: turret is a plain hexagonal cylinder full height (no triangular-to-quadrilateral transition), the five dominant gables collapse to two dormers, spindlework/lattice/sunburst ornament is absent, the fish-scale band renders as a dark stripe, chimneys are pale trim instead of red brick, and window rhythm is generic-regular rather than the documented long slender turret/bay windows. Footprint (19.1x11.4 m) is smaller than the stated 23.8x14.0 m overall because porches are excluded/ML shrink; porches partly compensate in the model, so fit is 3 with too-small flagged, identity itself confident (2.5 m, score 37.5).

Regression/detail check: Windows regular, no overlapping complexity; silhouette check — turret cone and finial correct in kind, chimneys present but wrong material, dormers are an understatement of documented gables rather than invention. Fix roof gables before ornament.

## Re-judge (independent, did not sculpt/fix) — stage-5 absent, candidate = stage-3

Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Roof is a plain steep hip with two small dormers; Section 7/photos show the hip intersected by five dominant gables (south centre-bay gable with diamond lattice/sunburst, west formal-entry gable, etc.), so the Queen Anne gabled silhouette is largely missing.
footprintProblem: too-small

NOTE: no rounds/stage-5.gltf existed and candidate.gltf was byte-identical to rounds/stage-3.gltf at re-judge time (2026-12-31 ~21:18 UTC, checked repeatedly from 21:04 UTC); no stage-5 fix had landed, so this Final verdict re-judges the unchanged stage-3 candidate as-is. If a fix lands later it needs a fresh re-judge superseding this section.

Render + Section 7/Photos cache-ks2-0 (south photo viewed: dominant centre gable, turret cone left, full porch). SW turret+six-sided cone, south/west porches, projecting bay, fish-scale band level, three chimneys present, orientation correct; turret plain hex cylinder (no triangular-to-quadrilateral transition), spindlework/lattice/sunburst absent, fish-scale band a dark stripe, chimneys pale not red brick, generic window rhythm. Footprint 19.1x11.4 m vs stated 23.8x14.0 m overall (porches excluded), identity confident (2.5 m, score 37.5). Regression/detail: windows regular, cone/finial correct in kind, dormers understate documented gables rather than invent.
