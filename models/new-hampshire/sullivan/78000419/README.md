---
nrhp_ref: 78000419
name: Trinity Church
state: new-hampshire
county: sullivan
city: Cornish Mills
address: W of Cornish Mills on NH 12-A
gers_id: d3d696d6-687f-4d15-8500-d115d465cea8
overture_version: 4
status: finished
held_reason: null
lon: -72.385102975
lat: 43.4666141
eave_height_m: 6.0
total_height_m: 11.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000419.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000419.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000419
sculpt: sculpt.py
anchor:
  lon: -72.385102975
  lat: 43.4666141
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d61c2098a31852c01dd59fb3bbbb454087fd9e58a71852c0b8f589f2bbbb4540e02efb75a71852c01f85eb51b8bb454065ee10b5a31852c084640113b8bb4540d61c2098a31852c01dd59fb3bbbb4540
  bbox:
  - -72.385221
  - 43.466555
  - -72.384985
  - 43.4666732
publishable: true
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 37c72178-5351-4a30-9a11-1f22ed9dd2bc
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78000419 — Trinity Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed. Identity: assumptive identity_held (exact published coords; ML length overreach).

## Evidence (Section 7 read; Photos PDF viewed)

1808 wood New England village church, originally 36x44ft with two porches and belfry with steeple, weathered clapboards, small-paned windows, king-post trusses; one porch removed, semicircular chancel added then removed. Photos viewed: west front elevation from NH 12A with tall square projecting tower/porch, door centre, three stacked small-paned tower windows, shuttered windows flanking at two levels; interior arched side windows.

## Match decision

REJECTED top 1db2627e 'Cornish Auto Center' (70.3m) by name/use. REASSIGNED to d3d696d6 (46.6m,226m2): published address 833 Route 12A and exact location 43.466625,-72.385102 coincide with this footprint centroid; width 12.2m matches 36ft, ML length 18.5m overreaches 44ft body (modelled 13.4m body + west tower inside outline). identity_held assumptive.
Chosen GERS `d3d696d6-687f-4d15-8500-d115d465cea8` v4, score 0.0, dist 46.6 m, area 226.0 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-72.385102975, 43.4666141), never the NRHP point (-72.38463821999994, 43.46700292500003).

## Model / stages / palette / heights

1. Massing: footprint-rooted main block/roof/tower forms per nomination, frame u at 0°.
2. Openings/features: doors, windows, dormers/bays/tower openings per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/belfry details, steps as documented; lettering not modelled.

Heights eave 6.0 m / total 11.8 m. Eave 6.0m/ridge 8.9m/tower cap 11.8m from 36x44ft body and west-front photo proportions.
Mapillary not used — NPS text/photos were sufficient. Unseen elevations follow the documented rhythm; gaps are flagged in the match decision.
5. Fix (stage-5, judge HELD 3.20): tower slimmed to projecting porch-tower width (v ±1.75→±1.4); shutter boxes moved flush onto main front wall at both levels so they no longer float beside tower; stacked tower windows and side arched rhythm unchanged.

## Judge reviews

# Judge review — 78000419 Trinity Church
Judge agent: separate judge (b78140e8-ed1c-4216-9836-0eddd6b5b573)
Scores (massing/openings/features/materials/footprint):
Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Remove/reposition the shutter boxes floating beside the tower front and slim the tower to the photo's projecting porch-tower width.
footprintProblem: too-big

Tall square west tower with flat cap (steeple gone), center door and three stacked tower windows match the west-front photo well.
Side arched windows and white clapboard/dark accent palette are correct; body length modelled inside the overreaching ML outline.
Front shutter boxes are placed on the tower plane at v=+-3.8, outside the tower, so they float beside it in the render.
Address/coordinate convergence supports identity; footprint length overreach caps fit.

## Re-judge after stage 5
Re-judge scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Side windows arched vs small-paned evidence and ML length overreaches 36x44 ft body.
footprintProblem: too-big
Tower slimmed to projecting porch-tower width and shutter boxes moved flush onto main front wall at both levels; floating-shutter defect gone in code.
Stacked tower windows, centre door, flat cap (steeple gone) and regular side rhythm match west-front photo.
Improvement from prior mean 3.20; no regression.
