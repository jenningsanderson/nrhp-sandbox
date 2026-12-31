---
nrhp_ref: '13000678'
name: Evangelical United Brethren Church
state: nebraska
county: nance
city: Fullerton
address: 501 Broadway St.
gers_id: ab8d851c-ca2d-45a7-b5b6-fe7cfe0c406d
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; chosen by size convergence 43x40ft; rejected nearer larger/merged/strip
  candidates
lon: -97.96850125
lat: 41.36296732
eave_height_m: 4.6
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000678.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000678.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000678
sculpt: sculpt.py
anchor:
  lon: -97.96850125
  lat: 41.36296732
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009610621dfd7d58c08d32d1d677ae44404917f60ffd7d58c0dd99098673ae4440b560f3bbfa7d58c07d91d09673ae4440035a5fc9fa7d58c0996ac1e677ae44409610621dfd7d58c08d32d1d677ae4440
  bbox:
  - -97.9685739
  - 41.3629005
  - -97.9684286
  - 41.3630341
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues; chosen by size convergence 43x40ft; rejected nearer larger/merged/strip
    candidates
  sculptor_agent: 27192706-1b02-41a3-a18a-6f9c2ca7877e
  judge_agent: cefcbb11-543d-42ab-805c-49ebe6b5e895
  fix_agent: 0b4f4b25-e00c-497c-b5cb-3bb6a39f01a5
  rejudge_agent: ed1158d5-9a73-441e-9d2c-7a9ad7d39432
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 13000678 — Evangelical United Brethren Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: judge HELD 3.0 at stage 3; stage-5 fix awaiting re-judge.

## Evidence

Gothic Revival one-story steepled-ell frame church, roughly 43x40ft, white wood clapboard, brick foundation, cross-gabled asphalt-shingle roof; bell tower in NW ell with steeply pitched pyramidal spire, gold-painted wooden shingles, open pointed-arch louvered belfry with pediment each side; entrance in tower, 3 concrete steps, double doors, pointed-arch stained-glass transom and north tower window; lancet stained/frosted double-hung windows: pair north, two singles east (rear, plus door, chimney below roofline, ramp), three singles south, pair west. Photos PDF not digitized; text only.

## Match decision

Chosen GERS `ab8d851c-ca2d-45a7-b5b6-fe7cfe0c406d` v1, score 22.3, dist 17.7 m,
area 173.8 m², sources OpenStreetMap. Chosen candidate ab8d851c score 22.3 dist 17.7m area 173.8m2 (12.1x14.8m) by size convergence with documented 43x40ft (13.1x12.2m, ~160m2). Explicitly rejected tied nearer candidates: 550.3m2 block and 1743.2m2 merged footprint (far too large) and 138.7m2 19.2x7.6m strip (wrong proportions). Score<34 so identity_held.
Anchor = footprint ring vertex-mean (-97.96850125, 41.36296732), never the NRHP point
(-97.96876399099995, 41.36283600200005).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 1.0°,
   model rect u -6.0..6.0, v -7.3..7.3 m), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented;
   lettering not modelled.

5. Fix round (stage 5, judge largest discrepancy): cut NE ell notch (south nave +
   north arm, tower in NW ell; notch orientation inferred, text-only), open louvered
   belfry (dark recessed core, corner posts, louver slats, pointed arch + pediment
   each side), gold-painted shingle spire (accent [0.78,0.58,0.18]), dark brick
   foundation band, rear chimney lowered to 4.5 m (below eave/roofline per text).
   Regression check: window counts unchanged, no added ornament beyond documented
   pediments/louvers.

Palette wall [0.94, 0.93, 0.9, 1], roof [0.32, 0.3, 0.3, 1], accent [0.78, 0.58, 0.18, 1] (gold spire), texture clapboard.
Heights eave 4.6 m / total 10.6 m. Eave 4.6m/main ridge 7.4m, tower spire to 10.6m, from one-story form+steep spire description; no Overture height. Total in spec is spire.
Gaps/inference are flagged in held_reason and match decision above; unseen elevations
follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 13000678 Evangelical United Brethren Church

Scores: 3/3.5/2.5/3/3 = 3.0
Verdict: HELD
Largest discrepancy: The steepled-ell form is filled in as a full rectangle and the bell tower reads as a solid block with a blue-grey pyramid, missing the gold-painted shingle spire, open pointed-arch louvered belfry and pediment on each belfry side.
footprintProblem: unsure-match

Independent judge (did not sculpt). Evidence: nomination Section 7 narrative in cache-ne1-2; Photos PDF not digitized (text-only, labelled honestly); render of candidate.gltf.

Critique: Massing/roof 3 — one-story cross-gabled church with NW tower is recognizable, but walls fill the ell notch so the documented steepled-ell plan is lost. Openings/bays 3.5 — lancet counts broadly follow text (north pair, east two singles plus rear door, south three, west pair, tower door/transom/north window), regularly placed. Features 2.5 — tower entrance/steps present, but belfry is not open/louvered, pediments absent, and the rear brick chimney rises well above the eave although text says it does not rise above the roofline. Materials/color 3 — white clapboard and dark asphalt roof are right; gold spire shingles are replaced by blue-grey accent and the brick foundation band is also blue-grey. Footprint fit 3 — chosen 173.8 m2 / 12.1x14.8 m candidate converges on documented roughly 43x40 ft and nearer oversize/strip candidates were explicitly rejected, but score 22.3 identity reassignment remains unsure and the rectangle does not prove the ell shape.

Regression/detail check: Lancet windows are regular, no statue/finial confusion; silhouette error is the solid belfry/spire treatment and over-tall chimney, not added ornament. Fix should cut the ell notch, open/louver the belfry with pediments, make spire gold and foundation brick, and lower the chimney.

## Re-judge (stage 5, independent, did not sculpt/fix)

Final scores: 3.5/3.5/3.5/3.5/3 = 3.4
Verdict: HELD
Largest discrepancy: Identity/footprint remains an unsure size-convergence reassignment (score 22.3, text-only, photos not digitized) and the inferred NE ell notch now underfills the rectangular footprint, so the steepled-ell orientation cannot be verified against the matched polygon.
footprintProblem: unsure-match

Evidence: nomination Section 7 in cache-ne1-2 (Photos PDF not digitized); renders of rounds/stage-3.gltf vs candidate.gltf (= stage-5, hash-verified). Critique: Massing/roof 3.5 — ell notch cut, cross-gables and NW tower now read as the documented steepled-ell, but notch orientation is inferred. Openings/bays 3.5 — lancet counts/regularity retained (north pair, east two, south three, west pair, tower door/transom/north window); east pair relocated to the inferred notch face. Features 3.5 — open louvered belfry with pediment each side and entrance/steps now present and rear chimney lowered below the roofline, though belfry pediments/louvers render as a skeletal, drooping assembly rather than crisp pointed-arch frames. Materials/color 3.5 — white clapboard, dark asphalt roof and gold-painted spire shingles now correct; foundation reads dark grey rather than brick and lancets read fully gold where text says only the fifth pane is coloured, the rest frosted. Footprint fit 3 — 173.8 m2 candidate still converges on documented roughly 43x40 ft with oversize/strip candidates rejected, but identity remains unsure.

Regression/detail check vs stage 3: No regression — window regularity/counts unchanged, solid blue-grey belfry/spire and over-tall chimney removed, no statue/finial/signage/dormer invented; added complexity (louvers, pediments, notch) is all documented. Remaining silhouette softness is belfry execution, not added ornament. Below pass bar on mean (3.4 < 3.5) with footprint identity unresolved.
