---
nrhp_ref: '05000377'
name: Zachariah School
state: north-carolina
county: greene
city: Wooten's Crossroads
address: NC 1239, 0.6 mi. S o NC 1244
gers_id: bd706b25-465c-4fce-babb-2b7839088f31
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; score 19.2, nearest 20.8m; long narrow school footprint, road
  match not in candidate evidence
lon: -77.69752853
lat: 35.52481733
eave_height_m: 3.7
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000377.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000377.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000377
  substitute_text: https://en.wikipedia.org/wiki/Zachariah_School
sculpt: sculpt.py
anchor:
  lon: -77.69752853
  lat: 35.52481733
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000053808351a46c53c013059f8b2bc34140834cd7b8a36c53c0aec964822bc341406bdcf698a36c53c09fc14b1531c34140ff3971dea46c53c0fff7962831c341406aa8ac01a56c53c0e4c8b9032bc34140a67ede54a46c53c0eacda8f92ac3414053808351a46c53c013059f8b2bc34140
  bbox:
  - -77.6975712
  - 35.524749
  - -77.6974852
  - 35.5249377
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; score 19.2, nearest 20.8m; long narrow school footprint,
    road match not in candidate evidence
  sculptor_agent: 766e66f3-59ae-4e73-8970-e506c9c48755 S3
  judge_agent: d681e7be-0eb7-4cf6-890e-73dad5124ae6 J3 independent (did not sculpt)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05000377 — Zachariah School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/refinement, = candidate). Status held: awaiting
independent judge; no judge scores claimed.

## Evidence

NPS PDFs not digitized. Substitute NRHP summary: 1920 Rosenwald school, one-story frame weatherboard, three classrooms; 1921 auditorium removed c.1967-69 (not modelled). No photos viewed.

## Match decision

Score 19.2, nearest 20.8 m, area 140.4 m2, margin 19.2. Long narrow footprint west of SR 1239 fits three-classroom school; identity_held flagged.
Anchor = footprint ring vertex-mean (-77.69752853, 35.52481733), never the NRHP point
(-77.69780024099998, 35.52474899600003).

## Model / stages / palette / heights

Stage1 long one-story block, gable roof; stage2 classroom window rhythm west, window bank east (inferred), centre door; stage3 cornice band, entry stoop canopy (inferred), chimney (inferred), steps.
Heights eave 3.7 m / total 5.9 m (basis in sculpt.py SPEC note).
Gaps/inference flagged in held_reason and above; unseen elevations follow
the documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 05000377 (independent judge J3, tranche-3; not the sculptor)

Scores: 3/3/2/3/3 = 2.8
Verdict: HELD
Largest discrepancy: Identity and detail are both thin: score 19.2 nearest footprint at 20.8 m with identity held, while window banks, centre entry, roof form, canopy and chimney are all inferred from Rosenwald type rather than documented for this school.
footprintProblem: unsure-match

Order of scores: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass = mean>=3.5, none<3, footprint>=3).

Evidence: NPS PDFs are not-digitized placeholders; judged against README substitute NRHP summary and render. No photos viewed; removed 1921 auditorium correctly not modelled.
Massing/roof 3: long one-story frame block (19.4x7.0 m) with gable roof fits a three-classroom Rosenwald school in type, but roof form/pitch and heights are inferred. Openings/bays 3: six classroom windows plus centre door on one long side and a nine-window bank on the other are regular and type-plausible, yet entirely undocumented; note the door/canopy side is labelled west in the script but geometry puts it on the east (-v) side, toward the road, which needs confirming. Features 2: entry stoop canopy and chimney are invented complexity with no documented feature modelled; no classroom/partition or Rosenwald window-bank detail is evidenced. Materials/color 3: white weatherboard follows the summary; roof, foundation and window accent colours are invented and windows render as tall red-brown doors. Footprint fit 3: polygon alignment is actually good (ANG 87.4 vs edges 88/178 degrees; footprint about 20.8x7.2 m, model offset matches), but the match itself remains unsure at score 19.2.
Regression/detail check: window banks are regular with no overlap; silhouette is a plain gable with one inferred chimney, no dormers/spire. The canopy/chimney are complexity without evidence. Fix first: confirm this is the school (address/photo/Mapillary), confirm entry side and window banks, and remove or evidence the canopy/chimney.
