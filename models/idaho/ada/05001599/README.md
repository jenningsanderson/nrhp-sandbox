---
nrhp_ref: 05001599
name: Bell, R.H. and Jessie, House
state: idaho
county: ada
city: Meridian
address: 137 E. Pine St.
gers_id: 72dfd539-313e-47de-a8b2-01af11b6421e
overture_version: 3
status: finished
held_reason: null
lon: -116.390411
lat: 43.611742
eave_height_m: 3.5
total_height_m: 7.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001599.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001599.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001599
sculpt: sculpt.py
anchor:
  lon: -116.390411
  lat: 43.611742
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c7832d76fb185dc0b0743e3c4bce4540c7832d76fb185dc042226de34fce45400dfca886fd185dc042226de34fce45400dfca886fd185dc0b0743e3c4bce4540c7832d76fb185dc0b0743e3c4bce4540
  bbox:
  - -116.390474
  - 43.611671
  - -116.390348
  - 43.611813
publishable: true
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
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05001599 — Bell, R.H. and Jessie, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"one-and-one-half-story wood frame Craftsman bungalow low gabled roof, gabled dormer each pitch, partially enclosed porch, rectangular plan approximately 30 by 52 feet concrete foundation, clapboard, side-gabled asphalt roof, centered dormers front/back ribbon three windows, exposed rafters/rake boards, porch enclosed under principal roof slope break, battered porch piers, brick interior slope chimney, east/west gables, rear addition." Photo corner front/east.

## Match decision

Nearest candidate 1.4m, 10.2x15.7m area159.4m2 vs documented 9.14x15.85m; model documented width inset. Next 9.0m small candidate rejected.
Anchor = footprint ring vertex-mean (-116.390411, 43.611742), never the NRHP point
(-116.39040516499995, 43.61165835600008).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing accent [0.10, 0.14, 0.18], proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers as
   documented; lettering not modelled. Two-tone split kept where documented.

Heights eave 3.5 m / total 7.3 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.88, 0.85, 0.78, 1], roof [0.38, 0.36, 0.34, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour; trim fixed cream.
Gaps: Casement ribbons plain sash; green trim represented cream trim.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Casement ribbons plain; end chimney masses overscaled
footprintProblem: none
Side-gabled Craftsman bungalow with centred three-window dormers on both pitches, enclosed porch under the slope break, battered piers and rear addition matches text/photo. Footprint 10.2x15.7m is close to documented 30x52ft.
