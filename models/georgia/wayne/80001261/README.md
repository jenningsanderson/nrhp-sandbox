---
nrhp_ref: '80001261'
name: Wayne County Courthouse
state: georgia
county: wayne
city: Jesup
address: Courthouse Sq.
gers_id: 7fc51e25-7d23-4ebd-a697-01ae6f7fad9c
overture_version: 1
status: finished
held_reason: null
lon: -81.8799634
lat: 31.6041436
eave_height_m: 8.5
total_height_m: 22.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001261.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001261.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001261
sculpt: sculpt.py
anchor:
  lon: -81.8799634
  lat: 31.6041436
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006b532b02527854c0c2604898b39a3f409f01f566547854c0910f7a36ab9a3f403c03d9a1507854c026cc0fb79e9a3f4008550f3d4e7854c0571dde18a79a3f406b532b02527854c0c2604898b39a3f40
  bbox:
  - -81.8801515
  - 31.6039843
  - -81.8797753
  - 31.6043029
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80001261 — Wayne County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Romanesque cross-plan two-story brick courthouse, tall pyramidally capped clock tower with open belfry over entrance, hooded clocks facing four directions, projecting corner pavilions, hipped roof sections with intersecting gables, stoop with recessed round-arch doorway, segmental-arch first-floor and round-arch second-floor windows with stone keystones, stone water table, metal cornice. Photos PDF not digitized; text-only.

## Match decision

Chosen GERS `7fc51e25-7d23-4ebd-a697-01ae6f7fad9c` v1, score 130.0, dist 0.0 m,
area 600.4 m², sources OpenStreetMap, margin 107.8.
score 130.0 point-in-footprint, name-sim 1.00, dist 0, area 600.4 m2, margin 107.8; 30.4x19.8 m rectangle.
Anchor = footprint ring vertex-mean (-81.87996340, 31.60414360), never the NRHP point
(-81.87984385199996, 31.604094995000025).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -44°),
   roof/tower/porch massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs/clocks as
   documented; lettering/clock hands not modelled.

Heights eave 8.5 m / total 22.0 m. Eave 8.5m/roof 11.5m/tower 22m from two-story + tall tower description; no Overture height.
Palette WALL [0.58, 0.33, 0.26, 1] / ROOF [0.3, 0.31, 0.34, 1] / ACCENT [0.85, 0.82, 0.75, 1],
texture brick, from evidence above. Gaps/inference flagged in
held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or text-only, as labelled) were the evidence.

## Judge reviews

# Judge review - 80001261 (Georgia j-ga11, independent judge, local only)

Scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: tall clock tower reads as a narrow pyramid-capped shaft with a single front clock disc, against the text-only description of an open belfry with hooded clocks facing four directions over the entrance
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Evidence: nomination Section 7/description + photos from cache-ga11 (text-only where Photos PDF not digitized), candidate.gltf render via pipeline/render_gltf_png.py vs stage-1, README match decision. Independent judge j-ga11, separate from sculptor, LOCAL ONLY; sculpt.py not edited. Wall texture renders beige in the PNG renderer, so materials judged from sculpt palette/spec.

TEXT-ONLY (Photos PDF not digitized). Cross-plan two-story brick mass, projecting corner pavilions with intersecting gables, hipped roof sections, recessed round-arch doorway on a stoop, arched windows both floors, stone water table and metal cornice are present in kind; identity secure (score 130, point-in, name match, 600.4 m2). Deductions: first-floor segmental arches modelled round like the second floor, stone keystones absent, belfry arches/clocks on side/rear faces missing, tower proportions (to 22 m) unverified and spindly in render, front orientation inferred NE. Brick/stone-trim palette plausible, roof colour inferred.
Regression/detail check: window bays regular, tower cap is pyramidal (not a spire/statue), no chimneys/dormers/signage invented. Stage-3 water table/cornice/clock are evidence-based but clock/belfry need four-face treatment.

## Re-judge rj-ga11 (independent re-judge, separate from sculptor/fixer, LOCAL ONLY)

Final scores: 4/4/4/3/4 = 3.80
Verdict: PASS
Largest discrepancy: hooded clocks sit below the open belfry rather than on the cap as the text states, and tower height/proportions remain unverified on a text-only record
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Candidate.gltf verified byte-identical to rounds/stage-5.gltf; rendered candidate and stage-3 with pipeline/render_gltf_png.py and compared against nomination Section 7/photos cache-ga11 and stage-3 for regression. Sculpt.py not edited. Wall texture renders beige in the PNG renderer, so materials judged from sculpt palette/spec.

TEXT-ONLY (Photos PDF not digitized). Stage-5: broader tower over the entrance with open belfry arches on all four faces between corner piers, hooded clock discs facing four directions, pyramidal cap, segmental first-floor vs round-arch second-floor windows, recessed round-arch doorway on stoop, corner pavilions with intersecting gables, hipped roof sections, stone water table and metal cornice. Identity secure (score 130, point-in, name match); brick/stone palette plausible, roof colour inferred, keystones not readable.

Regression/detail check: Regression vs stage-3: four-face belfry/clocks and broader tower are text-based, bays regular, cap is pyramidal not a spire/statue, no chimneys/dormers/signage invented.
