---
nrhp_ref: 85001319
name: Purnell House
state: new-hampshire
county: sullivan
city: Goshen
address: NH 10
gers_id: 03ee1f78-5dbe-418c-9fc7-982ec99a9b60
overture_version: 1
status: finished
lon: -72.1588723
lat: 43.308678
eave_height_m: 3.3
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001319.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001319.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001319
sculpt: sculpt.py
anchor:
  lon: -72.1588723
  lat: 43.308678
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000f0a721052a0a52c07ac4e8b985a7454049d345af2b0a52c0c2908b2084a745403db5faea2a0a52c05884acb882a74540f5e857842c0a52c077a38ff980a7454090f5d4ea2b0a52c0364470b77fa74540ebed85b8280a52c040fa264d83a74540f0a721052a0a52c07ac4e8b985a74540
  bbox:
  - -72.1589671
  - 43.3085851
  - -72.1587354
  - 43.3087685
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 91b43ba4-17e2-4eb4-9131-0676409844f7
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001319 — Purnell House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

c.1830 1.5-story cape 38x28ft 5x2 bays, clapboard, fieldstone foundation, granite steps, 6/6 sash plain surrounds, central door 4-light transom, brick chimney south ridge end; ell+garage 27x22ft 3x2 bays 2/2 sash, diamond bow window south side. Photo: front+south/north side, steep gable, shutters.

## Match decision

Chosen 03ee1f78 score28.6 dist11.4m area155.2m2: nomination main+ell area 99+55=154m2 exact convergence, west side NH10; assumptive identity_held (score<34). Next candidate 28.7m rejected (no size/road convergence).
Anchor = footprint ring vertex-mean (-72.1588723, 43.3086780), never the NRHP point [-72.15859512299994, 43.30867762200006].

## Model / stages / heights

1. Massing: footprint-rooted blocks/roofs per nomination dimensions, u at 40.0°.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: chimneys, bands, steps, dormers/porch/tower detail as documented; lettering not modelled.
5. Fix round (stage-5, awaiting re-judge): diamond bow window moved from main block south end to ell south/front side as faceted projection with diamond light above; ell end/rear windows added in regular rhythm (was sparse).

Heights eave 3.3 m / total 6.2 m (1.5-story cape eave/ridge from photo proportion + 28ft depth). Unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 85001319 Purnell House
Judge agent: separate judge (b78140e8-ed1c-4216-9836-0eddd6b5b573)
Scores (massing/openings/features/materials/footprint):
Final scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: Move the bow window to the ell's south side as documented; it is currently a box on the main block's south end.
footprintProblem: none

38x28 ft cape with 5-bay front, shutters, central door/transom, ridge-end chimney and recessed ell/garage match photos.
Steep gable proportions and white clapboard/dark accent palette correct.
Diamond bow window misplaced; ell bay rhythm sparse.
Footprint area matches nomination main+ell almost exactly; strong fit despite assumptive flag.

## Re-judge after stage 5
Re-judge scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Diamond light above the bow renders as a round disc and the bow body is a solid dark projection.
footprintProblem: none
Independent re-judge: bow window is now on the ell south/front side as documented, with regular ell end/rear windows added and no regression vs stage 3.
Main and ell dimensions match nomination closely; 5-bay front, shutters, transom and ridge-end chimney read well in render/photo comparison.
Mean improves 3.40 -> 3.80 and clears the pass bar.
