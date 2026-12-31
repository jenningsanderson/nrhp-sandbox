---
nrhp_ref: '82000289'
name: Paris Photo Studio
state: idaho
county: bear-lake
city: Paris
address: W. Center St.
gers_id: d2c6b42c-3bf7-48e7-8120-7c4989af4881
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.401686
lat: 42.2266645
eave_height_m: 4.6
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000289.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000289.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000289
sculpt: sculpt.py
anchor:
  lon: -111.401686
  lat: 42.2266645
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000847ea65eb7d95bc0bb26a435061d4540847ea65eb7d95bc04d83a279001d4540e622be13b3d95bc04d83a279001d4540e622be13b3d95bc0bb26a435061d4540847ea65eb7d95bc0bb26a435061d4540
  bbox:
  - -111.401817
  - 42.226577
  - -111.401555
  - 42.226752
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 1.0
  footprint_fit: 1.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000289 — Paris Photo Studio

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Paris Photo Studio 1916 W Center: diminutive hollow-tile commercial building approx 18x30ft, brick/stucco facade, centred glass entry filled transom between plate-glass display windows (right vertically mullioned), six square opaque mezzanine lights across facade, buff brick pilasters framing storefront, stucco above to modest parapet metal molding, large sign panel (lettering not modelled). Photo from northwest.

## Match decision

Point-in chosen d2c6b42c v2 score90.0 dist0.0 but 418m2 21.6x19.5m merged block vs documented 5.5x9.1m; studio modelled at documented scale inset toward NRHP-point/west side, remainder demoted to plinth, hence merged.
Anchor = footprint ring vertex-mean (-111.401686, 42.2266645), never the NRHP point
(-111.40160890699997, 42.22661961000006).
footprintProblem: merged

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 4.6 m / total 5.2 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.72, 0.6, 0.45, 1], roof [0.36, 0.34, 0.32, 1],
accent [0.1, 0.14, 0.18, 1], texture brick; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Position within merged footprint approximate; side/rear plain party walls.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 82000289

Scores: 4/4/3/3/1 = 3.00
Verdict: HELD
Largest discrepancy: The demoted cream plinth of the 418 m2 merged block dominates the plan and aerial view, dwarfing the documented 18x30 ft studio inset in its corner.
footprintProblem: too-big

The inset building itself reads as the documented studio: north facade with centred glass entry between plate-glass display windows, six square mezzanine lights, pilasters and modest parapet at correct 5.5x9.1 m scale. But the footprint is a merged block roughly eight times the building area and the slab, though low, dominates every aerial/plan reading, so footprint-fit is 1 and too-big caps the verdict. Stucco/sign panel above the lights is only a cream band.

## Fix round (stage-5)

Merged-block plinth made as quiet as defensible: 0.35 m, ground/earth (roof) tone instead of cream, panelized grid cap, no parapet edges; sign panel in wall material with molding, display windows mullioned/framed. Too-big cap likely remains (footprint ~8x documented studio) despite quieter plinth.
Scores/verdict above unchanged; separate re-judge follows.

Final scores: 4/4/3/3/1 = 3.00
Verdict: HELD
Largest discrepancy: The 418 m2 merged-block plinth still dominates plan/aerial views, dwarfing the documented 18x30 ft studio inset in its corner; too-big caps the verdict.
footprintProblem: too-big

Fix verified: plinth is now 0.35 m quiet ground/earth tone with panelized cap and no parapet edges, sign panel in wall material with molding, display windows mullioned/framed. The inset itself reads well (centred glass entry, plate-glass displays, six mezzanine lights, pilasters, modest parapet at documented scale) with no regression, but the footprint is roughly eight times the building area.
