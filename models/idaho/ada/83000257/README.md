---
nrhp_ref: '83000257'
name: Pierce-Borah House
state: idaho
county: ada
city: Garden City
address: W of Garden City off US 26
gers_id: 4604c429-c53b-4776-b2c5-bd03910bf248
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.3035185
lat: 43.65892075
eave_height_m: 5.8
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000257.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000257.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000257
sculpt: sculpt.py
anchor:
  lon: -116.3035185
  lat: 43.65892075
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f33cb83b6b135dc06919a9f754d4454023dbf97e6a135dc0bb0b941458d445409e60ff756e135dc09010e50b5ad445406ec2bd326f135dc00f9a5df756d44540f33cb83b6b135dc06919a9f754d44540
  bbox:
  - -116.303662
  - 43.658843
  - -116.303375
  - 43.658998
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83000257 — Pierce-Borah House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Queen Anne frame cottage, seven steep gables with flared eaves and decorated bargeboards, irregular asymmetrical but nearly rectangular plan, short ells from hipped main block with steep gabled upper half-story, gables two each north south and east front, square two-story tent-roofed tower behind left of entrance, low conical turret over gazebo porch around southeast corner, taller conical cap over round bay right behind entrance ell, lower clapboard upper shaped shingles, Doric porch columns; moved to present site in 1959. Photos views from east-southeast and southeast, 1959 move photo.

## Match decision

Chosen 4604c429 dist6.9 area228m2 20.6x11.1m nearly rectangular plan at post-1959 listed site; f8eb19f4 rejected as outbuilding/neighbour. Move predates listing. Hence none.
Anchor = footprint ring vertex-mean (-116.3035185, 43.65892075), never the NRHP point
(-116.30348640199998, 43.658794156000056).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at -19.1 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 5.8 m / total 10.8 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.84, 0.8, 0.72, 1], roof [0.42, 0.38, 0.34, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Seven gables reduced to principal cross gables; bargeboard patterns omitted; pergola not modelled.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 83000257 Pierce-Borah House (stage-3)
Scores: 3/2/2/3/3 = 2.60
Verdict: HELD
Largest discrepancy: Seven steep gables are token triangles, square tent-roofed tower and conical turret/gazebo porch barely read, and walls are largely blank.
footprintProblem: none
Evidence: NPS/photo: Queen Anne cottage seven steep flared gables decorated bargeboards, short ells hipped main block, gables two each north/south/east, square two-story tent tower, low conical turret over gazebo porch, taller conical round bay, clapboard/shaped shingles, Doric porch. Render: complex roof/gable count suggested and clapboard texture light, but porch/turret/bay absent and openings sparse. Candidate==stage-3.

## Re-judge (stage-5)
Final scores: 4/3/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: seven steep gables merge into an oversized roof mass; decorated bargeboards, square tent tower and pergola do not read
footprintProblem: none
Candidate verified identical to stage-5 and rendered z-buffered/texture-aware (clapboard mean [0.78,0.75,0.68]) at az45/225 against NPS text/photos. Cross-gables, conical turret/gazebo porch and round bay are present, but the cottage scale is roof-dominated.

## Final re-judge (stage-6)
Final scores: 4/3/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Seven steep gables still merge into an oversized dark roof mass, upper shaped-shingle faces are plain cream, and decorated bargeboards/square tent tower barely read.
footprintProblem: none
Candidate verified identical to stage-6 and rendered z-buffered/texture-aware (clapboard mean [0.88,0.86,0.81]) at az45/225 against NPS text/photos (evidence matches README/JUDGE). Separated cross-gables, conical gazebo turret, round bay, Doric porch and pergola are present and cottage scale improved, but roof dominance caps the score below PASS.
