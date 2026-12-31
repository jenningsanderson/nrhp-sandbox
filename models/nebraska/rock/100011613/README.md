---
nrhp_ref: '100011613'
name: Ash Creek Ranch Barn
state: nebraska
county: rock
city: Newport
address: 889th Road
gers_id: 1d67ec8d-a038-453e-ab06-de95b960359b
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; nomination not digitized; form inferred from footprint/type,
  unverified
lon: -99.29260725
lat: 42.7128718
eave_height_m: 3.9
total_height_m: 6.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011613.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011613.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011613
sculpt: sculpt.py
anchor:
  lon: -99.29260725
  lat: 42.7128718
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000fbc51110b8d258c035762e313b5b4540bf34fbf2b8d258c06cb2463d445b45404ce37217bcd258c066c7fc92435b454088748934bbd258c02f8be4863a5b4540fbc51110b8d258c035762e313b5b4540
  bbox:
  - -99.2927302
  - 42.7127236
  - -99.2924843
  - 42.71302
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 2.0
  - 2.0
  - 2.0
  - 5.0
  footprint_fit: 5.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; nomination not digitized; form inferred from footprint/type,
    unverified
  sculptor_agent: 43eb630e-a45b-4171-8ae2-4ed56d41ab99
  judge_agent: 9aef2fda-54e7-4574-ad8b-9eb0b5d1b088
  fix_agent: 18e3edde-d8ba-47a2-a419-e3ea0a8da74e
  rejudge_agent: 5ee91ae2-8fae-4495-858c-6e7d3881fd33
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100011613 — Ash Creek Ranch Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: judge HELD (see JUDGE.md); stage-5 fix awaiting separate re-judge.

## Evidence

NPS Text/Photos PDFs are 1,965-byte not-digitized placeholders (2025 listing); no Section 7/photos available in cache. Nebraska State Historical Society summary (web): built 1940 by rancher Rollo Allen 'Chic' Coffman, unaltered barn design uncommon in Rock County, excellent example of barns facilitating farming/ranching in agricultural transition in northeastern Sandhills fringe. Mapillary panorama search around point (600m) returned none. Form below is therefore INFERRED from footprint proportions + 1940 Nebraska ranch-barn type only: long barn, large end doors, small square side windows, weathered wood siding, metal roof. Door placement, colour and cupola (omitted) are unverified and flagged.

## Match decision

Chosen GERS `1d67ec8d-a038-453e-ab06-de95b960359b` v4, score 90.0, dist 0.0 m,
area 491.5 m², sources Microsoft ML Buildings. Score 90.0 point-in-footprint, margin 90; 15.9x30.9m rectangle, area 491.5m2, Overture height 6.09m. Identity confident; architectural detail evidence-poor.
Anchor = footprint ring vertex-mean (-99.29260725, 42.71287180), never the NRHP point
(-99.29260699999998, 42.712874000000056).

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.9×30.9 m frame (u at 8.3°),
   roof/massing per nomination and photos (see sculpt.py docstring).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, columns/porch/canopy/signage/chimneys/steps
   as documented; lettering not modelled.
5. Fix round (judge HELD 2.80, evidence-poor): roof form now documented -- History Nebraska nomination RFP (history.nebraska.gov/wp-content/uploads/2024/05/RFP-NRHP-nomination-RO00-024-with-contractual-services-form.pdf) calls it 'the gambrel-roofed barn on the Ash Creek Ranch'; stage-3 gable replaced with gambrel (eave 3.9 m, break 5.7 m, ridge 6.5 m), inferred side windows reduced 5->3 per side. Doors/colour/cupola remain unverified inference; nomination/photos still not digitized, evidence-poor flag stands.

Heights eave 3.9 m / total 6.5 m. Gambrel ridge 6.5m inferred, consistent with Overture height 6.09m; gambrel form documented (History Nebraska RFP, stage 5).
Palette wall [0.52, 0.45, 0.38], roof [0.6, 0.62, 0.63], accent [0.24, 0.2, 0.17],
texture clapboard, from evidence above. Gaps/inference are flagged in
held_reason, evidence and match decision; unseen elevations follow the
documented rhythm.

## Judge reviews

# Judge — 100011613 Ash Creek Ranch Barn (independent judge ne1-4, did not sculpt)

Scores: 3/2/2/2/5 = 2.80
Verdict: HELD
Largest discrepancy: The entire architectural form is inferred — nomination text/photos are not digitized (1,965-byte placeholders), so gable-vs-gambrel roof, door placement, siding colour and openings are unverified type-based guesses.
footprintProblem: none

Evidence checked: cache-ne1-4 placeholder PDFs, sculpt.py/README evidence note (1940, Rollo Allen 'Chic' Coffman, unaltered design per Nebraska State Historical Society summary; Mapillary search returned none), candidate render.
Critique: Footprint fit is the one solid element — point-in-footprint, margin 90, 15.9x30.9 m rectangle, ridge height 6.4 m consistent with Overture height 6.09 m, long-axis gable massing plausible for a 1940 ranch barn. Everything scored below that is honestly unverifiable: large end doors, hay-loft door, side doors, five small square side windows per side, weathered-wood palette and metal roof are inferred, and a cupola was correctly omitted rather than invented. Window regularity is clean and no complexity was added without at least a type rationale, but regularity of invented openings earns no evidence credit. This cannot pass on inference: obtain the nomination/photos or other imagery, then re-sculpt/re-judge against it. Ship held with evidence-poor flag as the README already states.

## Re-judge (independent, did not sculpt/fix; stage-5 candidate = stage-5.gltf)
Final scores: 4/2/2/2/5 = 3.00
Verdict: HELD
Largest discrepancy: Openings, door placement and siding/roof colour remain unverified inference — NPS nomination text/photos are still 1,965-byte not-digitized placeholders and no Mapillary imagery was found.
footprintProblem: none
Critique: Stage-5 gambrel roof is now documented (History Nebraska nomination RFP: 'the gambrel-roofed barn on the Ash Creek Ranch'), replacing stage-3 gable, with eave 3.9/break 5.7/ridge 6.5 m consistent with Overture height 6.09 m; inferred side windows reduced 5->3 per side, cupola correctly omitted. Footprint fit remains excellent (point-in-footprint, margin 90, 15.9x30.9 m). Regression check vs stage-3: simpler/less invented detail, regular openings, no added silhouette complexity. Cannot pass on inference for openings/features/materials; ship held evidence-poor until nomination/photos or imagery obtained.
