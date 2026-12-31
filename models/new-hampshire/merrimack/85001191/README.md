---
nrhp_ref: 85001191
name: South Danbury Christian Church
state: new-hampshire
county: merrimack
city: Danbury
address: US 4
gers_id: ace73016-81bc-4544-aa25-bd014f949af7
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity_held (merrimack-4 assumptive): identity/orientation
  unresolved, footprint long axis contradicts west-gable text, footprint fit 2 (JUDGE
  stage-5 re-judge)'
lon: -71.8863975
lat: 43.4828709
eave_height_m: 4.6
total_height_m: 8.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001191.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001191.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001191
sculpt: sculpt.py
anchor:
  lon: -71.8863975
  lat: 43.4828709
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000024e0c61cbaf851c056dee929cdbd4540ad67ad0dbaf851c0ea3b646fcebd45408fc12f9abaf851c03735d07ccebd4540122d1e83baf851c001023164d0bd4540b24f5b7ebbf851c072755b7dd0bd454070bcf1a4bbf851c0a90a5751cdbd454024e0c61cbaf851c056dee929cdbd4540
  bbox:
  - -71.8864529
  - 43.4828236
  - -71.8863558
  - 43.4829251
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality
    noted, iteration continues; identity_held (merrimack-4 assumptive): identity/orientation
    unresolved, footprint long axis contradicts west-gable text, footprint fit 2 (JUDGE
    stage-5 re-judge)'
  sculptor_agent: 8fd98dcf-421c-47dd-b654-50cd00ffeeaa
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001191 — South Danbury Christian Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

1.5-story clapboard main block, west gable to US4, narrower 1-story gable entry pavilion centered on facade with paired doors+sidelights, square 1-stage windowless tower with low pyramidal roof behind balustrade with pyramidal corner posts; sides 3 large 6/6 windows with louvered shutters; rear gable 6/6 window; granite foundation/steps. Photos viewed front/side.

## Match decision

Chosen ace73016 score27.7 dist12.3m area63.5m2 nearest <=25m on US4; rejected 2ccc757f 87.2m2 at 18.4m and 300e4ead 135.8m2 at 27.4m as larger neighbouring masses. Footprint is L-shaped/long-axis N-S vs text west-gable E-W axis - orientation discrepancy flagged, model rooted in footprint long axis, identity_held.
Anchor = footprint ring vertex-mean (-71.8863975, 43.4828709), never the NRHP point (-71.88620497899996, 43.48283679700006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.7x7.6 m frame (u at 86.0 deg), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, finials as documented; lettering not modelled.
5. Fix: tower narrowed to square 1.8m stage behind pavilion pediment with low pyramidal cap (total ~8.35m) behind balustrade/corner posts, paired front doors with sidelights, windows/shutters reduced to documented scale, model shifted to footprint u-bounds. Orientation/identity remains held. Judge 2.60 HELD; awaiting re-judge.

Heights eave 4.6 m / total 10.6 m from nomination form and photo proportion.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 85001191 South Danbury Christian Church
Judge agent: 139fbed8-256d-4b27-929e-574032580e0c
Final scores: 2/3/2/4/2 = 2.60
Verdict: HELD
Largest discrepancy: Tower is far too wide/tall and swallows the entry pavilion; narrow it to the photo's square stage set behind the pavilion pediment and lower the pyramidal cap behind the balustrade.
footprintProblem: unsure-match
Section 7/photos: 1.5-story main block, narrower 1-story west entry pavilion with paired doors+sidelights, square windowless tower with low pyramidal roof largely hidden by balustrade with tall pyramidal corner posts; 3 shuttered 6/6 per side.
Model gets side-window count, white clapboard, dark roof, shutters, balustrade/pinnacles and the documented cylindrical flue, but tower mass dominates the whole church in render.
Front is a single wide door, not paired doors with sidelights; window/shutter boxes are oversized.
Identity: assumptive, footprint long axis N-S contradicts west-gable E-W text and model rectangles overrun the L footprint — orientation/identity unresolved.

## Re-judge after stage 5
Re-judge scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Identity/orientation remains unresolved (assumptive match, footprint long axis contradicts west-gable text); verify building/orientation, and give balustrade a platform instead of floating rails.
footprintProblem: unsure-match
Improvement from 2.60: tower narrowed to square stage behind pavilion pediment with low pyramidal cap, paired doors with sidelights, and windows/shutters reduced to documented scale.
Three shuttered windows per side, white clapboard, balustrade/pinnacles and flue read correctly; held on footprint/orientation, with floating balustrade rails a minor regression in detail.
