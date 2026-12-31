---
nrhp_ref: '90000902'
name: Howard County Courthouse
state: arkansas
county: howard
city: Nashville
address: Jct. of N. Main St. and Bishop St.
gers_id: 7ddc5e26-0514-4878-a6d1-877486e197c8
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -93.84780337
lat: 33.94780243
eave_height_m: 8.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000902.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000902.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000902
sculpt: sculpt.py
anchor:
  lon: -93.84780337
  lat: 33.94780243
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000ba974572437657c05d514a0856f94040ef31a2fe447657c0e606431d56f94040009d9328457657c0971293814df94040b43396fa437657c08bdaa2714df940408498f0f0437657c0d7570d784ff94040d310fa3e417657c0d729fb534ff9404056aafa4b417657c04400cba54cf94040216f5e413f7657c0a90df38a4cf9404027463b133f7657c0fe48111956f9404097b0917f417657c015b9f13856f94040858abb8b417657c01db0abc953f940407ef2c17c437657c022e3ace353f94040ba974572437657c05d514a0856f94040
  bbox:
  - -93.8479711
  - 33.9476484
  - -93.8475998
  - 33.9479438
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 2.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90000902 — Howard County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence

1939 PWA Howard County Courthouse, Art Moderne: two-story load-bearing buff brick, H-shaped plan (taller central block, slightly lower front/east corner blocks, long rear/west office block projecting N+S), flat roofs behind brick parapet, black/green marble entrance surrounds, east front symmetrical monumental marble double-leaf entry+transom with integral flagpole, fixed windows in incised concrete panels, N/S elevations central marble entries flanked by bays (projecting bays 3 and 2 window bays), west rear two entrances + four central windows + flanking bays, 8-pane metal casements, geometric cornice band, single brick chimney at SW rear wall, concrete foundation. Section 7 read; B&W photo viewed.

## Match decision

Chosen GERS `7ddc5e26-0514-4878-a6d1-877486e197c8` v2, score 90.0, dist 0.0 m,
area 824.9 m², sources OpenStreetMap, Microsoft ML Buildings.
score 90.0 point-in-footprint, area 824.9 m2, margin 75.2; 13-point H outline matches nomination plan. Identity confident.
Anchor = footprint ring vertex-mean (-93.84780337, 33.94780243), never the NRHP point
(-93.84773380299998, 33.94793712000006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 33.4×32.3 m frame (u at -1.8°), roof/massing per nomination.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: porch/chimney/bands/signage/identity features as documented.

Heights eave 8.2 m / total 9.0 m from nomination form and photo
proportion. Palette wall [0.82, 0.74, 0.6, 1], roof [0.4, 0.38, 0.36, 1], accent [0.12, 0.12, 0.13, 1], texture brick.
Gaps/inference: H-plan sub-block dimensions approximated within footprint bbox; marble lettering not modelled; buff/black palette from text. Mapillary not used — NPS text/photo pages sufficient.

## Judge reviews

# Judge — 90000902 Howard County Courthouse

Independent judge (separate from sculptor), 2026-12-31. Evidence: nomination Section 7 + embedded/B&W photo pages from sculptor cache (Photos PDF placeholder where noted in README); candidate.gltf rendered with pipeline/render_gltf_png.py and compared with sculpt.py/README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 4/2/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: east and north/south openings and black marble entry surrounds are placed on bbox planes across the H-plan notches, floating in front of the recessed central block walls
footprintProblem: none

Identity: definite: score 90 point-in-footprint, H outline, 7ddc5e26-0514-4878-a6d1-877486e197c8.

Critique: H-plan massing with taller central block, lower east corner and west rear blocks, flat parapet roofs, buff brick, black marble surrounds, integral flagpole, cornice band and SW chimney match the nomination plan. Incised window panels are simplified. Regression/detail: bay rhythm regular where placed, flagpole correctly a pole not a spire, lettering omitted.
