---
nrhp_ref: 82004990
name: Laconia District Court
state: new-hampshire
county: belknap
city: Laconia
address: Academy Sq.
gers_id: 5ddd8e33-8072-4d9e-92b8-ab00df8d1b0a
overture_version: 2
status: finished
held_reason: null
lon: -71.4695715
lat: 43.52371255384616
eave_height_m: 11.0
total_height_m: 20.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004990.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004990.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004990
sculpt: sculpt.py
anchor:
  lon: -71.4695715
  lat: 43.52371255384616
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000e000000a0257e7b0dde51c02c0a606f07c34540404b57b00dde51c04a2943b005c34540f5ea2d2f0ade51c00f5949d004c34540c652245f09de51c06b2ffda60bc3454011b34de00cde51c0a6fff6860cc34540e173cc1e0dde51c08a0629780ac345404c3b90500ede51c072207fc40ac345403a2cc36e0ede51c01fe0a4c409c345406a0c84ae0ede51c02b1895d409c345400a044bbf0ede51c0e99ed04609c345406a3a96d20ede51c0f6f065a208c3454004ba40930ede51c0eab8759208c34540408dd6ac0ede51c01424b6bb07c34540a0257e7b0dde51c02c0a606f07c34540
  bbox:
  - -71.4696547
  - 43.5235844
  - -71.469322
  - 43.5238198
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 91abef9a-2b42-41ac-b9f7-b2bf939eaa31
  judge_agent: 42f0daec-e2ef-476d-ba57-7640561e482c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82004990 — Laconia District Court

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Brick former Laconia High School/district court: high basement + 2 classroom floors + full floor under slate mansard, tall central belfry; rectangle 7 bays wide x 6 deep, 3-bay central pavilion projecting west, 1-story entry porches west/east; tall classroom windows granite lintels/sills, brick cornice/dentils, large pedimented dormers with double windows, square wooden belfry double louvers, steep pyramidal fishscale-slate roof, weathervane; west central pediment round window; tall paneled chimneys north/south sides with corbeled crowns. Photo 1 north/west viewed.

## Match decision

CONFIDENT top candidate 5ddd8e33 score38.9 dist1.1m area475.8m2 class school (former high school); Belknap County Courthouse candidate rejected by name/position north.
Anchor = footprint ring vertex-mean (-71.4695715, 43.52371255384616), never the NRHP point
(-71.46931485699997, 43.52376469300003).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (u at 80°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/belfry/steps as documented;
   lettering/sign text not modelled.
5. Fix (stage-5, judge 3.40 HELD): hip replaced by steep slate mansard on main block + pavilion, pedimented dormers on all slopes, taller double-louver belfry with steep fishscale-course spire + weathervane (total 20.2 m), classroom windows regularised to rectangular (not arched everywhere), dark glass/slate palette. Regression check: 7x6 bay rhythm unchanged.

Heights eave 11.0 m / total 20.2 m (stage-5 taller belfry/spire/vane). Eave 11.0/total 20.2m belfry top from 4-floor form + Photo 1 proportion.
Gaps/inference flagged in match decision; unseen elevations follow documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 82004990 Laconia District Court
Judge agent: separate judge (42f0daec-e2ef-476d-ba57-7640561e482c)
Final scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: Replace hip roof with slate mansard, dormers on all slopes, and taller fishscale belfry spire.
footprintProblem: none
Rectangular 7x6-bay brick block, central pavilion, entry porches and side chimneys follow footprint/photo.
Tall regular classroom windows are disciplined but arched everywhere; central round window present.
Dormers only on one slope and belfry is squat pyramid versus tall pyramidal spire with double louvers in photo.
Confident former-high-school footprint; form held by roof/belfry silhouette, not identity.

## Re-judge after stage 5
Re-judge scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Side elevations show five window rows vs documented six bays deep; belfry spire remains partly swallowed by mansard in render.
footprintProblem: none
Steep slate mansards replace hips, pedimented dormers ring all slopes, classroom windows are rectangular and regular, and taller double-louver belfry with fishscale spire/vane restores silhouette. Dormer density is high but rhythmic, not a regularity regression. Improvement from prior mean 3.40.
