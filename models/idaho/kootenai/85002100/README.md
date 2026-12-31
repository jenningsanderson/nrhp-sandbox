---
nrhp_ref: '85002100'
name: Prairie School II
state: idaho
county: kootenai
city: Coeur d'Alene
address: Prairie Ave.
gers_id: ee3d3999-8698-4bb5-9dd1-f2e6e6e42e6c
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.8587639
lat: 47.744002585714284
eave_height_m: 3.4
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002100.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002100.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002100
sculpt: sculpt.py
anchor:
  lon: -116.8587639
  lat: 47.744002585714284
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000a51b17c4f6365dc01da4f1553cdf4740f90269b5f6365dc0729a4f6738df47400056478ef4365dc0e912697638df4740006d50a0f4365dc0bdaf253f3ddf47405e9d6340f6365dc02ef53d343ddf4740d5fe733df6365dc070a24c593cdf4740a51b17c4f6365dc01da4f1553cdf4740
  bbox:
  - -116.8588114
  - 47.7439088
  - -116.8586765
  - 47.7440566
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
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

# 85002100 — Prairie School II

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; no stage-4, judge gate).
Status held: stage-5 fix applied, awaiting independent re-judge. Judge scores in JUDGE.md (stage-3 gate).

## Evidence (Section 7 read; Photos PDF viewed)

18x36ft rectangular gable-roofed wood-frame school, gable entry wing extending from center toward road (north) perpendicular to lateral dimension, metal over wood shingle, narrow clapboard, chimney straddling ridge offset right, entry stoop shed roof on figure-four brackets, projecting verges with figure-four brackets, open eaves exposed rafters, small semicircular window in east and west gable ends, window panels along south facade. Photo from northeast.

## Match decision

chosen ee3d3999 score30.8 dist9.2m area151.9m2 T-ish outline over top-scored 834b9119 (300.3m2, too large for 18x36ft+entry wing) by size/shape convergence. Chosen ee3d3999-8698-4bb5-9dd1-f2e6e6e42e6c v4 score 30.8, dist 9.2 m,
area 151.9 m2. Anchor = footprint ring vertex-mean (-116.8587639, 47.744002585714284),
never the NRHP point (-116.85883050499996, 47.74382725700008).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 degrees).
2. Openings/features: documented bay rhythm, doors and windows.
3. Refinement: bands, chimneys, porch/balcony/steps, signs/cupolas as documented;
   lettering not modelled.

Heights eave 3.4 m / total 5.8 m from nomination form, documented dimensions
and photo proportion. Wall [0.78, 0.74, 0.68, 1], roof [0.62, 0.64, 0.65, 1], accent [0.10, 0.14, 0.18, 1], texture clapboard.
Gaps: heights and some bay positions from photo proportion where text is silent.
Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (judge defects)

Inset documented 18x36ft (5.5x11m) main block on low plinth, entry wing shortened to a 4m projecting stem (was stretched to main-block length), stoop shed on brackets, semicircular gable windows, south window panels. Plain sash dark glazing [0.10, 0.14, 0.18]; wall material carries baseColorFactor (wall colour) over light pattern texture so rendered colour matches documented colour without texture x baseColor double-darkening. FOOTPRINTS/anchor (ring vertex-mean) unchanged; footprintProblem: too-big. Candidate = `rounds/stage-5.gltf`; status remains held pending re-judge.

## Judge reviews

Scores: 2.5/3/3.5/3.5/2 = 2.90
Verdict: HELD
Largest discrepancy: 151.9m2 outline vs 18x36ft school; entry wing stretched to near main-block length
footprintProblem: too-big
Final scores: 3.5/3.5/3.5/3/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Entry wing shortened to a proper stem with stoop shed, semicircular gable windows and south panels, but dark wall band/patterned texture and oversize plinth remain
footprintProblem: too-big
