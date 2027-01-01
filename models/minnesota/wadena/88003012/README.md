---
nrhp_ref: '88003012'
name: Northern Pacific Passenger Depot
state: minnesota
county: wadena
city: Wadena
address: Off 1st St. Southwest
gers_id: 0f77cbaf-a160-4f0b-a213-0ddb36047630
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.13804204
lat: 46.44207482
eave_height_m: 3.8
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88003012.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88003012.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88003012
sculpt: sculpt.py
anchor:
  lon: -95.13804204
  lat: 46.44207482
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000af2fc84cd8c857c00b838d4699384740f637b23cd9c857c0d18ab9b596384740b57c6eb2d7c857c0489341a495384740925ed4eed7c857c0c02500ff94384740b7121505d5c857c008686cf992384740b7b6f0bcd4c857c0a9458ebe93384740b88e160cd3c857c0855b3e92923847409a05da1dd2c857c043d6091e953847406a7b05b3d3c857c09b49e53796384740a0d67e7cd3c857c0187f36cd96384740862c1c52d6c857c0ed8387c498384740152c1f93d6c857c0419c871398384740af2fc84cd8c857c00b838d4699384740
  bbox:
  - -95.1382591
  - 46.441973
  - -95.1378245
  - 46.4421776
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 2.5
  - 3.0
  - 2.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: mn6 sculptor tranche (2026-12-31 earlier run; agent id not recorded)
  judge_agent: 2e002fcd-8d9c-4aed-bac0-857bf55df454 (coordinator, did not sculpt;
    spawn unavailable)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88003012 — Northern Pacific Passenger Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1915 one-story brick depot 25x93ft, hipped asphalt roof, granite foundation/beltcourse at sills, four-bay central area projecting wider than side sections, 1/1 sash with transoms, panel/baggage doors N+S, large end windows, six-light shed dormers N+S, brick chimney mid south roof pitch, quoin-like corner brickwork. Photos pp.1,3,5 viewed.

## Match decision

Chosen GERS `0f77cbaf-a160-4f0b-a213-0ddb36047630` v1, score 34.9, dist 5.1 m,
area 390.0 m², sources OpenStreetMap. score 34.9, dist 5.1m, area 390.0m2, margin 31.5 over 100.6m2 neighbour; footprint 32.6m long with central projection matches 93ft depot plan (footprint wider than 25ft nominal: central projection to 15.2m, flagged).
Anchor = footprint ring vertex-mean (-95.13804204, 46.44207482), never the NRHP point
(-95.13818183699999, 46.44222113500007).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -24.4°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps/signage masses as documented; lettering not modelled.

Heights eave 3.8 m / total 7.4 m from nomination form and
photo proportion. Gaps/inference: Footprint wider than documented 25ft (7.6m) width - modelled to footprint central projection, identity held for judge; dormer/chimney positions approximate. Unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — wadena 88003012

Judge: coordinator agent 2e002fcd-8d9c-4aed-bac0-857bf55df454 (did not sculpt this building; sculptor was an earlier mn-tranche agent, id not recorded). Independent of sculptor; subagent spawn was unavailable this run, so one coordinator judged all 38 — labelled honestly, not six separate judges.
Evidence: nomination text/photos in cache (or text-only/not-digitized as noted in README), building README match decision, render of candidate.gltf compared with photo/text.

Scores: 4/2.5/3/2.5/3.5 = 3.10
Verdict: HELD
Largest discrepancy: openings sparse and brick beige; otherwise strong roof
footprintProblem: none

Critique: Twin hip roofs, dormer, chimney match photo well. Detail: WADENA sign absent, windows regular.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar models remain held and iteration continues in later rounds (fix + separate re-judge owed, spawn unavailable this run).
