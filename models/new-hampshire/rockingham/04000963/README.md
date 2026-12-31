---
nrhp_ref: 04000963
name: Stevens Memorial Hall
state: new-hampshire
county: rockingham
city: Chester
address: Jct. NH 121 and NH 102
gers_id: d91dec99-069b-48b1-ad5b-889c7552448c
overture_version: 2
status: held
lon: -71.2573539375
lat: 42.9569398875
eave_height_m: 8.0
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000963.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000963.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000963
sculpt: sculpt.py
anchor:
  lon: -71.2573539375
  lat: 42.9569398875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000004a0625717bd051c067d47c957c7a4540e6eac72679d051c009be0e417a7a4540c22beee478d051c08cf84ecc7a7a4540574a856778d051c02d38cd4c7a7a45408747872c77d051c00d2d57e47c7a4540f211e79777d051c0a27664517d7a45408245347076d051c09b7faac07f7a45401b182fcc78d051c02f4db626827a45404a0625717bd051c067d47c957c7a4540
  bbox:
  - -71.2575343
  - 42.9568559
  - -71.2572289
  - 42.9570969
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04000963 — Stevens Memorial Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence

1910 Stevens Memorial Hall, 2.5-story wood-frame Queen Anne/Colonial Revival, modified rectangle, raised granite foundation, bracketed slate hipped roof dormers chimneys, white clapboards pilasters, north facade: 3-story square bell tower NW corner copper bellcast roof, center Colonial Revival entry porch Tuscan columns, shallow 2-story NE pavilion canted bay, massive semicircular Gibbs windows 2nd story east+west, Palladian window tower north 2nd, diamond transoms. Photos viewed. Footprint south protrusion = rear/kitchen mass.

## Match decision

Identity: confident. Top d91dec99 score60.5 dist4.5m area348.7 name exact - confident. Rejected 7d8f297f Chester Public Library, bfcfcd7c post office.
Chosen GERS `d91dec99-069b-48b1-ad5b-889c7552448c` v2, score 60.5, dist 4.5 m,
area 348.7 m². Anchor = footprint ring vertex-mean
(-71.2573539375, 42.9569398875), never the NRHP point (-71.25758866299998, 42.956916170000056).

## Model / stages / heights

1. Massing: footprint-rooted blocks/roof forms per nomination (frame u at 55°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, tower/belfry/dormers as documented.

Eave 8.0/hip ridge 11.4m from 2.5-story form + photos; tower bellcast to 14.6 above total field. Unseen elevations follow documented rhythm. Mapillary not used.

## Stage 5 fix

5. Rear south protrusion articulated (shed roof, 3x2 windows, rear door, side windows — was a blank 6.8 m box); NE pavilion given its canted three-sided bay with windows on all three faces plus hipped pavilion roof; tower roof rebuilt as tiered bellcast copper-patina (accent) with finial, belfry louvre strips on three faces; facade bays regularised either side of centre door and porch narrowed so windows no longer crowd it; windows now roof-dark glass so accent can be copper, granite foundation in trim.

## Judge reviews

# Judge review — 04000963 Stevens Memorial Hall
Judge agent: 30ed97ee-0195-41e3-abd5-bd66e1e0d86e (separate judge)
Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Rear south protrusion is a huge blank 6.8 m box with no openings and the NE pavilion lacks its canted three-sided bay; articulate both and make the tower roof bellcast copper.
footprintProblem: complex
NW-corner three-story bell tower, hipped slate roof, dormers, chimneys and center entry porch are all present in the right places.
Massive semicircular Gibbs windows on east/west and the tower Palladian window are represented as arches.
However the tower cap is a plain brown pyramid, not the bellcast copper roof with finial in the photo, and its belfry stage lacks the louvered openings.
The blank rear mass dominates the south render, front windows crowd the porch, and the footprint is a complex modified rectangle the boxes only approximate.

## Re-judge after stage 5
Re-judge scores: 3/4/4/3/3 = 3.40
Verdict: HELD
Largest discrepancy: Bellcast tower roof is over-tiered into a stacked pagoda and chimneys render slate-grey (mat='roof'), not brick; smooth the bellcast profile and restore brick chimneys.
footprintProblem: complex
Rear south mass is articulated (shed roof, 3x2 windows, rear door), NE canted bay and belfry louvres added, facade bays regularised clear of the porch — real gains vs stage 3.
Regression: copper accent displaced brick, so chimneys/dormer glass lost their colours, and the three stacked pyramids overstate the bellcast silhouette.
Improvement vs prior 3.20 but still below bar; Gibbs/Palladian windows remain crude arches on a complex footprint.
