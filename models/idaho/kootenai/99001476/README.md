---
nrhp_ref: '99001476'
name: Crane, Silas W., and Elizabeth, House
state: idaho
county: kootenai
city: Harrison
address: 201 S. Coeur d'Alene Ave.
gers_id: db8ffeab-90fa-44eb-9e2c-202801d4d57d
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.78577715555555
lat: 47.45221544444444
eave_height_m: 3.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99001476.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99001476.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99001476
sculpt: sculpt.py
anchor:
  lon: -116.78577715555555
  lat: 47.45221544444444
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000760cd98a47325dc0c8c562e5e1b947408e90268348325dc0fc5c2338e4b94740692ad54f49325dc0d92a1c9ce3b94740da5548f949325dc0a9a04731e5b94740c7dee6e84c325dc0fdbe7ff3e2b9474056574ff74b325dc0d45fafb0e0b94740f793313e4c325dc00abb287ae0b94740df6b088e4b325dc09a4d36d4deb94740760cd98a47325dc0c8c562e5e1b94740
  bbox:
  - -116.7859442
  - 47.4521127
  - -116.7856166
  - 47.4523069
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 99001476 — Crane, Silas W., and Elizabeth, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; no stage-4, judge gate).
Status held: stage-5 fix applied, awaiting independent re-judge. Judge scores in JUDGE.md (stage-3 gate).

## Evidence (Section 7 read; Photos PDF viewed)

One-story frame dwelling, Queen Anne remodeled Craftsman, weatherboard/shiplap walls vertical corner boards, intersecting gable roofs corrugated metal, two primary wings (taller west-facing front wing with porch/door, south wing same size lower ridge/eaves) plus south addition dining/shed, front ell paneled door with large window and two pairs of 9/1 sash to right with crown moldings, pair in south ell front, single 9/1 north/east, front porch spanning west end of north wing shed roof on battered columns low shiplap wall steps with handrail at north end, small north side porch similar, rafter ends at cropped eaves, two brick chimneys through gable peaks, concrete piers skirted crawlspace. Photos PDF viewed.

## Match decision

top candidate score36.4 dist3.6m area281.9m2 diagonal merged outline incl additions; wings laid to fill extent. Chosen db8ffeab-90fa-44eb-9e2c-202801d4d57d v1 score 36.4, dist 3.6 m,
area 281.9 m2. Anchor = footprint ring vertex-mean (-116.78577715555555, 47.45221544444444),
never the NRHP point (-116.78558158299995, 47.45222946400003).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 35 degrees).
2. Openings/features: documented bay rhythm, doors and windows.
3. Refinement: bands, chimneys, porch/balcony/steps, signs/cupolas as documented;
   lettering not modelled.

Heights eave 3.6 m / total 6.4 m from nomination form, documented dimensions
and photo proportion. Wall [0.93, 0.93, 0.91, 1], roof [0.62, 0.64, 0.65, 1], accent [0.10, 0.14, 0.18, 1], texture clapboard.
Gaps: heights and some bay positions from photo proportion where text is silent.
Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (judge defects)

Two primary wings inset inside 281.9m2 merged outline on low plinth with south addition demoted low; porch shed roof lowered and paired 9/1 windows moved to uncovered north face so porch no longer buries front windows; small north porch added. Plain sash dark glazing [0.10, 0.14, 0.18]; wall material carries baseColorFactor (wall colour) over light pattern texture so rendered colour matches documented colour without texture x baseColor double-darkening. FOOTPRINTS/anchor (ring vertex-mean) unchanged; footprintProblem: too-big. Candidate = `rounds/stage-5.gltf`; status remains held pending re-judge.

## Judge reviews

Scores: 2.5/2.5/2.5/3/2 = 2.50
Verdict: HELD
Largest discrepancy: 281.9m2 merged outline with demoted ground slab; porch roof buries front windows
footprintProblem: too-big
Final scores: 3.5/3.5/3/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Twin intersecting gables, paired 9/1 windows and front porch now uncovered, but chimneys are nubs and wings sit inset in 281.9m2 merged outline on a plinth
footprintProblem: too-big
