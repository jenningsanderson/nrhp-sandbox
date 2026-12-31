---
nrhp_ref: 80000313
name: New Durham Town Hall
state: new-hampshire
county: strafford
city: New Durham
address: Main St. and Ridge Rd.
gers_id: 3c6d4bf5-3872-4fca-aa48-aae5c898037b
overture_version: 2
status: finished
lon: -71.1639182
lat: 43.434702
eave_height_m: 7.2
total_height_m: 16.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000313.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000313.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000313
sculpt: sculpt.py
anchor:
  lon: -71.1639182
  lat: 43.434702
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c7b13f9a7bca51c0e7673403a6b745401f95acd47dca51c00f0fbcb5a7b7454012cab1ab7fca51c02ad9fb9ea2b74540bae644717dca51c06c729deba0b74540c7b13f9a7bca51c0e7673403a6b74540
  bbox:
  - -71.1640424
  - 43.4345984
  - -71.1637941
  - 43.4348056
publishable: true
held_reason: null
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
  sculptor_agent: 0b6cf77a-5eef-429e-bbf1-8d9450ebb49a
  judge_agent: 7e20d308-a741-48b8-8184-2bb9ed34e52b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000313 — New Durham Town Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1908 Italianate/Colonial Revival, rectangular wood frame clapboard main block 38x63 ft, hipped roof bracketed eaves granite foundation, north entry double doors recessed, transom, triangular pediment hood on scroll brackets, paired 1/1 above, denticular frieze, east/west elevations six windows (2nd transom lights, 1st string course), gable dormers N/E/W paired windows, NE corner 5.5-ft-square four-level clock/bell tower pilasters, louvered bell level, hipped roof cross gables circular clock faces, 6-ft weathervane, tall narrow tower windows; rear ell/vault addition and non-contributing fire station/shed not modelled. Photo viewed: white hall, tower left of front, dark hip roof, dormer, pediment hood.

## Match decision

Top candidate 3c6d4bf5 name exactly 'New Durham Town Hall' dist 87.1 m (NRHP point offset SW), plan 19.5x12.4 m vs nomination 19.2x11.6 m main block: name+size convergence, confident. Rejected b95e68f6 550 m2 nearer footprint (fire-station scale, no name).
Anchor = footprint ring vertex-mean (-71.1639182, 43.4347020), never the NRHP point.
Mapillary not used — NPS text/photos were sufficient.

## Model / stages / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 62.2°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/steps/dormers as documented; lettering not modelled.

Heights eave 7.2 m / total 16.5 m from nomination form, stated dimensions and photo proportion.

## Judge reviews

# Judge review — 80000313 New Durham Town Hall
Judge agent: separate judge
Final scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Side elevations show 4 windows per floor vs documented six and clock discs sit on tower roof without cross-gable frames; add bays and gable clock housings.
footprintProblem: none
White clapboard hip-roof hall, NE clock/bell tower, dormers and pedimented entry hood match photo.
Front paired windows, tower narrow windows and weathervane silhouette are convincing.
Bracketed eaves/dentil band and granite foundation are indicated.
Signage lettering is absent (acceptable), but clock/belfry level is simplified where photo shows louver plus cross-gable dial.
