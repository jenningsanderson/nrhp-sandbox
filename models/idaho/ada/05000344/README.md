---
nrhp_ref: '05000344'
name: Star Camp
state: idaho
county: ada
city: Star
address: N. Star Rd. and W. 3rd St.
gers_id: 64ff12f1-2ec9-4691-ba0c-18dadae85e12
overture_version: 2
status: finished
held_reason: null
lon: -116.494407
lat: 43.694971249999995
eave_height_m: 2.6
total_height_m: 7.92
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000344.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000344.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000344
sculpt: sculpt.py
anchor:
  lon: -116.494407
  lat: 43.694971249999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ceddae97a61f5dc08a00a777f1d84540bf0e9c33a21f5dc0198d7c5ef1d845401e17d522a21f5dc06326512ff8d845402ee6e786a61f5dc0041e1840f8d84540ceddae97a61f5dc08a00a777f1d84540
  bbox:
  - -116.494543
  - 43.694866
  - -116.494271
  - 43.695076
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.4
  scores_massing_openings_features_materials_footprint:
  - 5.0
  - 4.0
  - 4.0
  - 4.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05000344 — Star Camp

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Tabernacle "barn-like square measuring seventy-two feet in both directions, monitor-style roof, concrete foundation/slab, peak approximately twenty-six feet, eight-foot exterior walls north/south, central open space forty feet wide, north/south areas sixteen feet, two large doors centered east end, seven hinged six-by-seven-foot doors north and south walls, shiplap siding, standing seam metal roof." Photo monitor barn form.

## Match decision

Candidate 15.0m, 21.9x23.2m bbox area494.9m2 vs documented 72x72ft=21.95m square/482m2; dimension convergence confirms identity despite point offset. Model documented square inset.
Anchor = footprint ring vertex-mean (-116.494407, 43.694971249999995), never the NRHP point
(-116.49454919599998, 43.69473344900007).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing accent [0.10, 0.14, 0.18], proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers as
   documented; lettering not modelled. Two-tone split kept where documented.

Heights eave 2.6 m / total 7.92 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.78, 0.72, 0.62, 1], roof [0.55, 0.56, 0.55, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour; trim fixed cream.
Gaps: Hinged door hardware omitted; stage interior not visible/modelled.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 5/4/4/4/5 = 4.40
Verdict: PASS
Largest discrepancy: Hinged side-door count/detail simplified
footprintProblem: none
Square monitor-roof tabernacle matches documented 72x72ft plan and ~26ft peak; side hinged doors, centred east double doors, shiplap and standing-seam metal roof all read. Footprint dimensions converge with the text despite point offset.
