---
nrhp_ref: 87001425
name: Downing, Lewis, Jr., House
state: new-hampshire
county: merrimack
city: Concord
address: 33 Pleasant St.
gers_id: 2e2be624-fcfe-4ed9-9058-466658aed4b4
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -71.537882
lat: 43.2030733
eave_height_m: 7.8
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001425.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001425.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001425
sculpt: sculpt.py
anchor:
  lon: -71.537882
  lat: 43.2030733
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000074999a046fe251c0ca8ae1ea009a4540467d923b6ce251c0dff94509fa99454041f4a44c6ae251c09128b4acfb9945406f10ad156de251c04c35b396029a454074999a046fe251c0ca8ae1ea009a4540
  bbox:
  - -71.538026
  - 43.202943
  - -71.537738
  - 43.203204
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 8fd98dcf-421c-47dd-b654-50cd00ffeeaa
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87001425 — Downing, Lewis, Jr., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

1851 two-and-half-story frame Italianate house, rectangular plan with two cross-gables, eave brackets, east side entrance porch, 3 corbeled chimneys, octagonal louvered window in five attic gables, corner pilasters, first-floor bay windows, 6/6 sash; north Pleasant St gable front 1 bay with bay window below and paired windows above; rear ell/screen porch south. Photos viewed north/east.

## Match decision

Chosen 2e2be624 score90 dist0 point-in-footprint area297.4m2 11.3x27.1m house+ell merged; rejected f1174d89 47.5m2 at 9.8m (garage/barn, second contributing building, not modelled separately). Confident.
Anchor = footprint ring vertex-mean (-71.537882, 43.2030733), never the NRHP point (-71.53780680499995, 43.20298243700006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 11.3x27.1 m frame (u at 30.0 deg), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, finials as documented; lettering not modelled.

Heights eave 7.8 m / total 10.8 m from nomination form and photo proportion.
Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge HELD 3.00): second cross-gable added (two cross-gables repositioned, subordinate ridges); octagonal disc windows now in five attic gables (north + both ends of both cross-gables); rear ell narrowed/lowered (7.8m wide, eave 5.4/ridge 7.6m) so it no longer rivals main block; duplicate protruding east porch removed, enclosed porch shortened; bay-window caps, corner pilasters, north shutters added; chimneys brick-tone (was green accent).

## Judge reviews

# Judge review — 87001425 Downing, Lewis, Jr., House
Judge agent: 139fbed8-256d-4b27-929e-574032580e0c
Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Add the second cross-gable (five attic gables with octagonal windows) and subordinate the rear ell, which currently rivals the main block.
footprintProblem: merged
Section 7: 2.5-story Italianate, rectangular plan with two cross-gables, octagonal louvered window in all five attic gables, eave brackets, east entrance porch, 3 corbeled chimneys, corner pilasters, first-floor bay windows; north gable front 1 bay, bay window below, paired windows above.
Model codes north bay+paired windows, disc attic windows, brackets, porch, bays and 3 chimneys, but only one cross-gable is built.
Bay windows are plain rectangles, corner pilasters/shutters missing, chimneys green-accent not brick, porch duplicated/protruding east.
Footprint merges house+ell (297 m2); ell massing is too large/tall relative to photos.

## Re-judge after stage 5
Re-judge scores: 4/3/4/3/3 = 3.40
Verdict: HELD
Largest discrepancy: East entrance porch reads as enclosed shed-roof box, not the documented open one-story porch; bay windows remain plain rectangles and chimneys are roof-grey, not brick.
footprintProblem: merged
Improvement vs prior 3.00: second cross-gable added with octagonal discs in five attic gables, rear ell narrowed/lowered and no longer rivals main block, duplicate east porch removed, pilasters/shutters/bay caps added.
No window-regularity regression; side first-floor openings remain sparse/generic.
Merged house+ell footprint still limits fit to 3; just below pass bar.
