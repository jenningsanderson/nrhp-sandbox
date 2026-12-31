---
nrhp_ref: '83000256'
name: Funsten, Bishop, House
state: idaho
county: ada
city: Boise
address: 2420 Old Penitentiary Rd.
gers_id: ea598426-7a44-48bd-bc29-ba533a396b98
overture_version: 2
status: finished
held_reason: null
lon: -116.16274849999999
lat: 43.60322475
eave_height_m: 7.4
total_height_m: 12.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000256.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000256.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000256
sculpt: sculpt.py
anchor:
  lon: -116.16274849999999
  lat: 43.60322475
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000dbe044f46b0a5dc02d42b11534cd4540a6ed5f59690a5dc0697407b133cd4540b29b19fd680a5dc001df6dde38cd4540e78efe976b0a5dc0f530b43a39cd4540dbe044f46b0a5dc02d42b11534cd4540
  bbox:
  - -116.162839
  - 43.60314
  - -116.162658
  - 43.603309
publishable: true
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
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83000256 — Funsten, Bishop, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

two-and-a-half-story frame Queen Anne remodel, tall hipped block with gabled ells front and sides and hipped rear extension, first story and porch walls random-coursed Boise sandstone, front porch curves around right past side ell and left to outset corner gazebo then terrace to rear, gazebo hipped roof metal finial, conical turret roof of two-and-a-half-story round tower at right front, Doric column groups, pediment gablets, Palladianesque gable windows, upper shaped shingles flared at base; moved to site east of Boise in 1976 and restored, stone chimneys absent. Photo view from southwest.

## Match decision

Point-in ea598426 score90 dist0 area225m2 17.6x12.9m at post-1976 listed site; 7ad8f060 rejected as neighbouring building. Move predates 1983 listing, extant at matched site. Hence none.
Anchor = footprint ring vertex-mean (-116.16274849999999, 43.60322475), never the NRHP point
(-116.16275023799994, 43.60319578200006).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 84.2 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 7.4 m / total 12.8 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.78, 0.72, 0.62, 1], roof [0.4, 0.36, 0.32, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Curved porch squared; shingle patterns not differentiated; finials plain.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 83000256 Funsten, Bishop, House (stage-3)
Scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Round tower body is sunk under its conical cap, wrap porch has solid parapet instead of Doric groups/railing, and gabled ells/gablets are muddled.
footprintProblem: none
Evidence: NPS/photo: 2.5-story Queen Anne tall hip block gabled ells, stone first story/porch walls, porch curves to corner gazebo, conical turret right front, Doric groups, Palladianesque gable windows, shaped shingles. Render: turret cone, wrap porch, gazebo token and two-tone walls present; stone lower dark band, dormer window sits in roof slope. Candidate==stage-3.

## Re-judge (stage-5)
Final scores: 4/3/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: random-coursed stone first story and porch walls read as a plain cream band and the curved porch is squared
footprintProblem: none
Candidate verified identical to stage-5 and rendered z-buffered/texture-aware (mean [0.73,0.67,0.58]) at az45/225 against the NPS photo. Tall hip block, gabled ells, conical turret, gazebo and wrap porch with Doric groups/rail read well; shaped shingles are not differentiated.

## Final re-judge (stage-6)
Final scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Palladianesque gable groups are clipped by/float in the roof slopes (left group arched against the text) and the upper shaped shingles remain plain cream with thin dark bands.
footprintProblem: none
Candidate verified identical to stage-6 and rendered z-buffered/texture-aware (ashlar mean [0.73,0.63,0.50]) at az45/225 against NPS text/photo (evidence matches README/JUDGE). Tall hip block with gabled ells, conical turret, corner gazebo, curved wrap porch with Doric groups/railing and random-coursed stone first story/porch walls now read; no chimneys, as documented.
