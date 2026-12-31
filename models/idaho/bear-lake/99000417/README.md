---
nrhp_ref: '99000417'
name: Scofield, Anna Nielsen, House
state: idaho
county: bear-lake
city: Fish Haven
address: 2788 US 89
gers_id: d8635b5c-2ab5-4e71-8323-c36392390116
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.39699475
lat: 42.038116
eave_height_m: 3.9
total_height_m: 7.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000417.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000417.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000417
sculpt: sculpt.py
anchor:
  lon: -111.39699475
  lat: 42.038116
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a68e9fd769d95bc03acf3351df044540b3171b0467d95bc05eedcd14df044540dd68b6e166d95bc015a529a7e2044540d0df3ab569d95bc0f1868fe3e2044540a68e9fd769d95bc03acf3351df044540
  bbox:
  - -111.3970851
  - 42.0380579
  - -111.3969044
  - 42.0381741
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 99000417 — Scofield, Anna Nielsen, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Irregular balloon-frame Folk Victorian, beaded weatherboard, asphalt roof, one-over-one sash flat casements; southern one-and-one-half story side-gabled hall-parlor core + rear kitchen ell, wide front porch turned posts/brackets, central entry picture window south sash north, large core chimney, south ell porch, east ell gable; northern c.1910 wing perpendicular narrow street end angled three-sided bay integral roof, north wall pair sash NE corner, east gable sash, rear small porch, 1930s hipped bathroom addition. Photo from highway west.

## Match decision

Nearest candidate 21.9m, 14.9x12.8m area172.4m2; irregular composite house size fits, next candidates 28.4m/35.5m larger rejected. Offset point hence unsure-match.
Anchor = footprint ring vertex-mean (-111.39699475, 42.038116), never the NRHP point
(-111.39667737299999, 42.038268843000026).
footprintProblem: unsure-match

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing accent [0.10, 0.14, 0.18], proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers as
   documented; lettering not modelled. Two-tone split kept where documented.

Heights eave 3.9 m / total 7.1 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.88, 0.85, 0.78, 1], roof [0.38, 0.36, 0.34, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour; trim fixed cream.
Gaps: Picture windows plain; turned spindle porch simplified to posts/rail.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Plain rectangular 172m2 outline 21.9m from the NRHP point does not corroborate the irregular composite wings/bays/porches
footprintProblem: unsure-match
Modelled southern core, kitchen ell, porches, bay and northern wing are plausible against the text, but identity rests only on nearest/size reasoning with larger alternatives nearby and a generic rectangle; that is insufficient to lift the unsure-match cap.
Fix round (stage 5): form only — composite wings/bay/porches inset inside the outline (porch/bay no longer overshoot), angled bay sash, porch post capitals/rails, quiet plinth. Identity/unsure-match cap remains. Scores/verdict unchanged; awaiting separate re-judge.

Final scores: 4/3/4/4/2 = 3.40
Verdict: HELD
Largest discrepancy: Plain rectangular outline 21.9m from the NRHP point does not corroborate identity of the irregular composite house
footprintProblem: unsure-match
West/front elevation and iso now show composite wings, angled three-sided bay with sash, wide porch with post capitals/rails and ell porches inset inside the outline without overshoot, plausible against the text; form improved with no regression. Identity still rests on nearest/size reasoning, so the unsure-match cap keeps it HELD.
