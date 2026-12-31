---
nrhp_ref: 96000616
name: Remick, Capt. Enoch, House
state: new-hampshire
county: carroll
city: Tamworth
address: 4 Great Hill Rd.
gers_id: e812f522-7658-42bc-9297-ed59e1bbccf0
overture_version: 4
status: held
lon: -71.2667468
lat: 43.8603544
eave_height_m: 7.6
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000616.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000616.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000616
sculpt: sculpt.py
anchor:
  lon: -71.2667468
  lat: 43.8603544
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000afdaeb9312d151c05d78149d1bee454056c334c211d151c0b83f170d19ee4540c86d45ac0fd151c03a8ec4701aee45400eb5125f12d151c0241928df22ee45400940924811d151c0a07c8b9823ee4540b53e9b0b12d151c04c8c65fa25ee4540aea6a1fc13d151c03bb1e2af24ee45401aea663513d151c042a89c4022ee4540c647307a13d151c0487f791222ee45400e6d5bef12d151c049579f6120ee4540afc0464813d151c096f4e62620ee4540622937f611d151c00904f0051cee4540afdaeb9312d151c05d78149d1bee4540
  bbox:
  - -71.2668449
  - 43.8601395
  - -71.2665816
  - 43.860534
publishable: false
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held (carroll-3): merged house+wagon-shed/barn footprint,
  identity assumptive, footprint fit below bar (JUDGE)'
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held (carroll-3): merged house+wagon-shed/barn
    footprint, identity assumptive, footprint fit below bar (JUDGE)'
  sculptor_agent: 8e4cb58c-b398-451e-819e-f6673c7b709e
  judge_agent: a16e8c90-dc57-4241-82c7-734f8dfd55db
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96000616 — Remick, Capt. Enoch, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

Ca1808/1830/1850 south-facing 2.5-story L-plan woodframe, granite foundation, standing-seam metal gable roof N-S, 2 brick chimneys, clapboard pilasters/modillions; 5-bay pedimented south facade center double entry sidelights, Palladian window above, 15/15 gable window, flat portico; 8-bay west elevation, east screened porch, offset 1.5-story NW rear addition. Photo 1 viewed (SE). Wagon shed/barn N in merged footprint not modelled.

## Match decision

Chosen e812f522 polygon-overlap1.00 score30 dist282m from 69-acre parcel point, 361.2m2 merged footprint whose S portion is L-plan house (11.2m south front, long N-S ell) + N merged shed/barn; assumptive identity_held, complex/merged flag. Other overlap candidates rejected as outbuildings/neighbours (rectangular shed, irregular barns).
Chosen GERS `e812f522-7658-42bc-9297-ed59e1bbccf0` v4, score 30.0, dist 282.0 m,
area 361.2 m², sources Microsoft ML Buildings. Identity: assumptive identity_held.
Anchor = footprint ring vertex-mean (-71.2667468, 43.8603544), never the NRHP point
(-71.27034776170038, 43.860566116382586).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 24.6°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/veranda/steps, signs as
   documented; lettering not modelled.

Heights eave 7.6 m / total 10.8 m. Eave 7.6m/ridge 10.8m 2.5-story photo proportion.
Unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

5. Fix round (stage-5, judge HELD 3.20): house separated from the merged north wagon shed/barn -- house roof/ell stop at v=1.0 and the north merged mass is now a low weathered-shingle shed/barn with barn door and loft opening, not a house continuation; 8-bay west elevation and east windows now cover the house only, second chimney moved onto the house ell. Screened east porch rebuilt as a supported 1-story porch (deck, ground-to-roof columns, screen panels, sloped roof) replacing the floating second-floor slab. Regression/detail: 5-bay pedimented south facade, Palladian window and regular bay rhythm unchanged. Merged-footprint identity remains assumptive/flagged.

## Judge reviews

# Judge review — 96000616 Remick, Capt. Enoch, House
Judge agent: a16e8c90-dc57-4241-82c7-734f8dfd55db (separate judge)
Final scores: 3/4/3/4/2 = 3.20
Verdict: HELD
Largest discrepancy: Separate house from merged north shed/barn footprint; support screened porch roof
footprintProblem: merged
5-bay pedimented south facade, Palladian window, flat portico, 8-bay west elevation and chimneys match photo.
Screened east porch roof floats on columns at wrong height; north merged mass not differentiated.
Footprint merges house with wagon shed/barn — footprint fit below bar, identity assumptive.

## Re-judge after stage 5
Re-judge scores: 3/4/4/4/2 = 3.40
Verdict: HELD
Largest discrepancy: Merged wagon shed/barn footprint; identity assumptive
footprintProblem: merged
House separated from north merged mass, now a low weathered-shingle shed/barn; screened east porch rebuilt supported at 1-story height with deck, columns and screen panels.
5-bay pedimented facade, Palladian window and regular rhythm unchanged. Improvement +0.20 over prior 3.20; HELD on footprint.
