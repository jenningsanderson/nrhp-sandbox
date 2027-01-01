---
nrhp_ref: '80001107'
name: Long County Courthouse
state: georgia
county: long
city: Ludowici
address: GA 99
gers_id: db284d48-27d0-446d-ad35-4a5181b9aa73
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -81.74140533
lat: 31.70774053
eave_height_m: 7.3
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001107.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001107.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001107
sculpt: sculpt.py
anchor:
  lon: -81.74140533
  lat: 31.70774053
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000bf219e36746f54c03386de8728b53f400647c9ab736f54c05c751daa29b53f40ad742d10736f54c0dba2714d26b53f408b7ca87e6f6f54c09567b9c72db53f40bb2bbb60706f54c0da77a0a932b53f406c5a2904726f54c08f2e803a2fb53f407259e086736f54c0ef03eb9337b53f40b29e5a7d756f54c0b6114f7633b53f4024fe17be746f54c07d1fb3582fb53f40d6bcf440756f54c0f4273b472eb53f40bf219e36746f54c03386de8728b53f40
  bbox:
  - -81.741546
  - 31.7076157
  - -81.7411801
  - 31.7078793
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 849eb630-3028-4036-9f0e-87c7120f58c4
  judge_agent: 8e7fc25d-0fe5-4061-ab78-e54f798aa0f0
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80001107 — Long County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1926 Neoclassical brick courthouse, essentially rectangular/box-like, two stories, central section projecting slightly forward+rearward flanked by wings, front central two-story pedimented portico with Tuscan columns, rear ell from one wing. Photos PDF NOT digitized - text-only.

## Match decision

Chosen GERS `db284d48-27d0-446d-ad35-4a5181b9aa73` v4, score 90.0, dist 0.0 m,
area 494.5 m², margin 51.5 over next candidate, evidence ['point-in-footprint', 'dist 0.0m'],
candidate name None. Anchor = footprint ring vertex-mean (-81.74140533, 31.70774053),
never the NRHP point [-81.74152186599997, 31.707826441000066].

## Model / stages / palette / heights

1. Massing: footprint-rooted 22.9×21.6 m frame (u at -148.5°, front +v, scaled to footprint area), blocks/roof per nomination.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos as in sculpt.py.
3. Refinement: bands/porch/tower/chimneys/brackets as documented; lettering not modelled.
5. Fix round (stage-5, judge largest discrepancy): rebuilt massing inside outline extents: recessed wings, central section projecting front/rear, rear ell within envelope (no area-scaled rectangle plus additions); openings re-seated on wing/centre planes; hip roof labelled inference. Regression-checked vs stage-3; no added complexity without evidence.

Heights eave 7.3 m / total 9.6 m. Gaps/inference: Text-only; roof form inferred Neoclassical hip; footprint irregular (wings/ell) scaled rectangle+projections.
Mapillary not used — NPS text/photos (or text-only where noted) were the evidence.

## Judge reviews

# Judge review - 80001107 Long County Courthouse (long County, Georgia)

Separate independent judge (j-ga6), not the sculptor. Local only; sculpt.py not edited.
Evidence: Thematic nomination description viewed; Photos PDF not digitized - text-only; render viewed.
Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Rectangular block scaled to footprint area plus added central projection and rear ell double-counts the irregular footprint; roof form is invented.
footprintProblem: wrong-shape

## Critique

Massing/roof: box-like two-story massing, slightly projecting central section and rear ell follow the text, but the hipped roof is inferred (text gives no roof form) and the near-square 22.9x21.6 m envelope makes wings/central section hard to read. Openings/bays: regular six-plus-center front and three-bay sides are plausible but generic - the nomination gives no bay counts, and the center door/window sit behind the projection/portico plane. Features: two-story pedimented portico with four Tuscan-type columns is the documented identity feature and is present; little else is documented or modelled. Materials/color: brick palette correct, trim generic. Footprint fit: 10-vertex outline already contains the projections/ell; a full rectangle scaled to its 495 m2 area with projection and ell added again overfills/wrong-shapes it.

## Regression / detail check

Regression/detail: stages present, candidate = stage-3. No irregular-window regression; pediment/portico silhouette is correct in kind. Fix first: build massing from the outline extents (wings + projection + ell) instead of area-scaled rectangle plus additions, and label the hip roof as inference.

## Re-judge (rj-ga6, independent, stage-5)

Separate re-judge agent, not sculptor/fixer. Evidence: nomination Section 7 text + photos from cache-ga6 (text-only where Photos not digitized); candidate.gltf rendered via pipeline/render_gltf_png.py and verified identical to rounds/stage-5.gltf (md5), compared vs stage-3 render. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 2/3/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Three separate hip roofs (plus ell hip) fragment the box-like massing and the portico projects beyond the outline; roof form is invented (text silent).
footprintProblem: wrong-shape

Critique: Wings recessed, centre projects front/rear and ell is inside envelope in plan, openings re-seated, two-story pedimented Tuscan portico present, brick palette correct. But stage-5 roof treatment is a silhouette regression from stage-3's single hip: valleys between wing/centre hips, centre roof taller, portico columns/roof outside footprint extents.

Regression/detail check: Regression vs stage-3: plan fit improved but roof silhouette regressed to triple-hip complexity without evidence. Window regularity plausible/generic (no bay counts in text); pediment is a pyramid cap, not a true pediment.
