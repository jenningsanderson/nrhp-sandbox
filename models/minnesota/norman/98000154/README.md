---
nrhp_ref: '98000154'
name: Ada Village Hall
state: minnesota
county: norman
city: Ada
address: 404 W. Main St.
gers_id: 4edde44d-102e-40c2-8d19-1b42beaa0855
overture_version: 4
status: finished
held_reason: null
lon: -96.5165699
lat: 47.2999703
eave_height_m: 7.4
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000154.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000154.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000154
sculpt: sculpt.py
anchor:
  lon: -96.5165699
  lat: 47.2999703
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b15fc1470e2158c0df0495a762a64740f867ab370f2158c0f9d115116aa6474009409248112158c083cfc59569a647408c971359102158c06902452c62a64740b15fc1470e2158c0df0495a762a64740
  bbox:
  - -96.5166799
  - 47.299871
  - -96.5164966
  - 47.3001119
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: mn5 sculptor tranche (2026-12-31 earlier run; agent id not recorded)
  judge_agent: 2e002fcd-8d9c-4aed-bac0-857bf55df454 (coordinator, did not sculpt;
    spawn unavailable)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 98000154 — Ada Village Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1903-04 two-story Classical Revival village hall, cream Ada brick (exterior painted light in photo), approx. 30x80ft, north-south, wood-shingled gable roof with wooden pedimented gable ends, semicircular fanlight and patterned brickwork in south pediment (belfry/acroteria removed), brick belt course below second-story window tops, south facade dominated by partially recessed second-story wooden balcony in a wide segmental-arched opening on seven massive brackets with ball pendants, iron balustrade and added flagpole, tall narrow oval windows with simulated keystones flanking balcony and around corners, fire-equipment entrance below (reduced, pedestrian door), segmental-arched west entrances, closely spaced tall narrow segmental-arched side windows, second story taller. Nomination photo viewed.

## Match decision

Chosen GERS `4edde44d-102e-40c2-8d19-1b42beaa0855` v4, score 20.7, dist 19.3 m,
area 247.2 m², sources Microsoft ML Buildings. Only candidate within 150m: score 20.7, dist 19.3m, area 247.2m2, footprint 9.7x25.5m matching the documented 30x80ft (9.1x24.4m) plan and north-south alignment parallel to the tracks. Assumptive by score threshold but identity confident on size/orientation convergence; flag identity_held per brief.
Anchor = footprint ring vertex-mean (-96.5165699, 47.2999703), never the NRHP point
(-96.51686946299998, 47.29982733700007).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 10°, u -5.8..3.9 m, v -10.2..15.3 m about anchor), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented; lettering not modelled.

Heights eave 7.4 m / total 10.2 m from nomination form, documented
dimensions and photo proportion. Gaps/inference: Paint colour from B/W photo (light), balcony recess simplified to projecting deck, oval windows as discs, side bay count from photo rhythm. Unseen elevations
follow the documented rhythm. Mapillary not used — nomination evidence was sufficient.

## Judge reviews

# Judge review — norman 98000154

Judge: coordinator agent 2e002fcd-8d9c-4aed-bac0-857bf55df454 (did not sculpt this building; sculptor was an earlier mn-tranche agent, id not recorded). Independent of sculptor; subagent spawn was unavailable this run, so one coordinator judged all 38 — labelled honestly, not six separate judges.
Evidence: nomination text/photos in cache (or text-only/not-digitized as noted in README), building README match decision, render of candidate.gltf compared with photo/text.

Scores: 4/3.5/3.5/3/3.5 = 3.50
Verdict: PASS
Largest discrepancy: side bay rhythm slightly sparse; otherwise identifiable
footprintProblem: none

Critique: Gable hall, balcony, pediment, regular openings, pale walls match photo. Detail: balcony/signage band present, windows regular.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar models remain held and iteration continues in later rounds (fix + separate re-judge owed, spawn unavailable this run).
