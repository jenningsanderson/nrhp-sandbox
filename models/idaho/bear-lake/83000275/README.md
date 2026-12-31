---
nrhp_ref: '83000275'
name: Stucki, J. U., House and Outbuildings
state: idaho
county: bear-lake
city: Paris
address: S. 1st, West
gers_id: 31557e10-1cda-4f34-886a-876fec2de475
overture_version: 2
status: finished
held_reason: null
lon: -111.40434450000001
lat: 42.225839
eave_height_m: 5.0
total_height_m: 8.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000275.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000275.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000275
sculpt: sculpt.py
anchor:
  lon: -111.40434450000001
  lat: 42.225839
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005de15d2ee2d95bc0a8c821e2e61c454046072461dfd95bc0a8c821e2e61c454046072461dfd95bc0a6608db3e91c45405de15d2ee2d95bc0a6608db3e91c45405de15d2ee2d95bc0a8c821e2e61c4540
  bbox:
  - -111.40443
  - 42.225796
  - -111.404259
  - 42.225882
publishable: true
footprint_problem: one-of-several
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
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83000275 — Stucki, J. U., House and Outbuildings

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Two frame sections: "tall one-and-a-half story block of I-house proportions on the south, narrow gable end facing east, entry centered in long south side; one story ell to north lateral ridgebeam central door flanked by side windows, shed entry porch; shed addition rear intersection plan approximately square; three interior chimneys; shiplap; half-hexagonal one-story bay centered street side with balcony turned balustrade; triple wall dormers south side." Barns also nominated. Photo view from southeast.

## Match decision

Chosen candidate 3.4m, polygon-overlap 1.00, 14.1x9.5m area134.0m2; square composite house fits, barns outside. 235.4m2 candidate southwest rejected.
Anchor = footprint ring vertex-mean (-111.40434450000001, 42.225839), never the NRHP point
(-111.40441446697082, 42.22576509891505).
footprintProblem: one-of-several

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing accent [0.10, 0.14, 0.18], proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers as
   documented; lettering not modelled. Two-tone split kept where documented.

Heights eave 5.0 m / total 8.5 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.85, 0.8, 0.7, 1], roof [0.38, 0.36, 0.34, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour; trim fixed cream.
Gaps: Barns not modelled; king-post gable ornament omitted.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: East bay/balcony projection and king-post ornament simplified; barns omitted
footprintProblem: one-of-several
South long side has centred entry, flanking windows and triple wall dormers; east gable end has bay/balcony; north one-storey ell and three chimneys read in plan/iso. Composite house fits the 14.1x9.5m outline, barns outside it.
