---
nrhp_ref: 85000474
name: New Hampton Community Church
state: new-hampshire
county: belknap
city: New Hampton
address: Main St.
gers_id: 2cba1159-19fe-48b3-9cb0-799e4c8dc763
overture_version: 4
status: finished
held_reason: null
lon: -71.648412275
lat: 43.6063216
eave_height_m: 6.8
total_height_m: 17.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000474.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000474.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000474
sculpt: sculpt.py
anchor:
  lon: -71.648412275
  lat: 43.6063216
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ed5d280582e951c04a1ef4119dcd45408898b78f81e951c09a99999999cd4540c6ab07277de951c075bd7ed29acd4540f5d0e39c7de951c02642d94a9ecd4540ed5d280582e951c04a1ef4119dcd4540
  bbox:
  - -71.6485608
  - 43.60625
  - -71.6482637
  - 43.6063932
publishable: true
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: ebad1fea-9c32-445c-a9c0-86fed5a1c00c
  judge_agent: 42f0daec-e2ef-476d-ba57-7640561e482c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000474 — New Hampton Community Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: assumptive match identity_held: nearest <=25m, form/size convergence only; awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF photo 1 viewed)

Greek Revival wooden church, west gable to Main St, 1-story high main block over exposed basement, flush-board 3-bay west facade, recessed entry behind distyle-in-antis pedimented portico (2 Doric columns), 3-stage tower above portico (base, clock stage with round black clock, open belfry, low hip cap + weathervane), clapboard sides with wide pilasters, entablature/box cornice, metal gable roof, 2 brick chimneys near east end, 3 tall double 6/6 windows each side + blank west bay, side entry NE, semicircular stained-glass rear window, 1-story hip kitchen addition at rear basement. Photo 1 (west front) viewed.

## Match decision

ASSUMPTIVE identity_held: nearest candidate 23.0m, score17.0, 262.8m2 rectangular 22.1x11.9m E-W block SW of NRHP point - size/orientation converge with west-gable church on Main St; named candidate 8d692726 is New Hampton Town Office (rejected, wrong identity, 59.3m). No name/address convergence in footprint data, so flagged.
Chosen GERS `2cba1159-19fe-48b3-9cb0-799e4c8dc763` v4, score 17.0, dist 23.0 m, area 262.8 m².
Anchor = footprint ring vertex-mean (-71.648412275, 43.606321600), never the NRHP point (-71.64802408899999, 43.60646621400008).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs/towers per nomination (u at 101°, front at +v).
2. Openings/features: doors/windows/bays per Section 7 and photo 1.
3. Refinement: bands/cornices, chimneys, columns/porch/steps, clocks/spires as documented; lettering not modelled.

Heights eave 6.8 m / total 17.2 m from nomination form and photo proportion.
Unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 85000474 New Hampton Community Church
Judge agent: separate judge (42f0daec-e2ef-476d-ba57-7640561e482c)
Final scores: 4/4/4/4/3 = 3.80
Verdict: PASS
Largest discrepancy: Verify assumptive footprint against Main St frontage; deepen distyle-in-antis portico recess.
footprintProblem: unsure-match
West-gable Greek Revival church, three-stage tower and rear kitchen addition match photo form.
Flush three-bay front, three tall side windows, rear stained-glass arch and clock disc are documented and regular.
Doric columns, pilaster strips, tower bands, weathervane cap and two chimneys present.
Nearest rectangular outline converges in size/orientation but has no name/address proof; footprint 3.
