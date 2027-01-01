---
nrhp_ref: '100012386'
name: Teien Central School
state: minnesota
county: kittson
city: Teien Township
address: 1395 160th Avenue
gers_id: e2531191-e96e-4dd5-85ee-3c3e9f60c6a3
overture_version: 1
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; identity_held: score 31.2<34, exact plan-form match'
lon: -97.10620567
lat: 48.60182495
eave_height_m: 6.5
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100012386.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100012386.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100012386
sculpt: sculpt.py
anchor:
  lon: -97.10620567
  lat: 48.60182495
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000043424aa2cd4658c0729648580a4d484043424aa2cd4658c0bb0cffe9064d4840dfb023c4cb4658c0bb0cffe9064d4840dfb023c4cb4658c01afb928d074d48404b22fb20cb4658c01afb928d074d48404b22fb20cb4658c025b78196094d4840dfb023c4cb4658c025b78196094d4840dfb023c4cb4658c0729648580a4d484043424aa2cd4658c0729648580a4d4840
  bbox:
  - -97.1063009
  - 48.6017735
  - -97.106148
  - 48.6018782
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality
    noted, iteration continues; identity_held: score 31.2<34, exact plan-form match'
  sculptor_agent: mn2 sculptor tranche (2026-12-31 earlier run; agent id not recorded)
  judge_agent: 2e002fcd-8d9c-4aed-bac0-857bf55df454 (coordinator, did not sculpt;
    spawn unavailable)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100012386 — Teien Central School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1904 large wood-framed two-story Georgian Revival school, 32'8 in N-S x 26'8 in E-W, nearly square massing except projecting east bay holding entrance hall/stair tower; truncated hipped roofs (brown asphalt shingles, metal low-slope flats), entrance bay truncated hip just below classroom roof, small gabled portico on east facade of projecting bay (brackets, 4x4 columns, decorative shingles in pediment), gable dormer on north roof slope (south dormer removed), concrete foundation, wood lap siding under partial vinyl (white), 1/1 double-hung windows: east first floor four (two small flanking portico, two on main mass), stair tower second floor three, classroom east second floor one, south three+three, west four+four, north historically windowless; five-panel white entry door; bell/cupola removed to ground NE corner (not modelled on roof), brick chimney removed. NPS PDFs not digitized (placeholder); evidence from MN SHPO nomination PDF (Section 7 + Figure 15 photo viewed).

## Match decision

Chosen candidate 0: score 31.2 (below 34), dist 8.8 m (nearest, <=25 m), area 117.9 m2. Footprint 8.4 m E-W main block + 2.9 m east projecting bay x 11.6 m N-S matches documented 26'8 in E-W main + east entrance bay and ~32'8 in N-S; rural intersection of 160th Ave/County Rd 7 and 140th St per nomination. Identity confident by exact plan form despite score<34; flag identity_held per brief rule. Next candidate 92 m away rejected.
Anchor = footprint ring vertex-mean (-97.10620567, 48.60182495), never the NRHP point [-97.10631655099996, 48.60169466600007].

## Model / stages / palette / heights

1. Massing: footprint-rooted masses at frame angle 0 deg per nomination/photos.
2. Openings/features: documented bay rhythm, doors and windows.
3. Refinement: cornices/bands, pediments/porch/chimneys/signage slabs as documented; lettering not modelled.

Heights eave 6.5 m / total 9.2 m from documented dimensions and photo proportion.
Palette WALL [0.92, 0.9, 0.85, 1], ROOF [0.45, 0.32, 0.24, 1], ACCENT [0.25, 0.23, 0.2, 1], texture clapboard.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — nomination text/photos (or MN SHPO nomination for Teien) were sufficient.

## Judge reviews

# Judge review — kittson 100012386

Judge: coordinator agent 2e002fcd-8d9c-4aed-bac0-857bf55df454 (did not sculpt this building; sculptor was an earlier mn-tranche agent, id not recorded). Independent of sculptor; subagent spawn was unavailable this run, so one coordinator judged all 38 — labelled honestly, not six separate judges.
Evidence: nomination text/photos in cache (or text-only/not-digitized as noted in README), building README match decision, render of candidate.gltf compared with photo/text.

Scores: 3.5/3/3/3/4 = 3.30
Verdict: HELD
Largest discrepancy: openings fewer than documented east/south/west counts; near pass
footprintProblem: none

Critique: MN SHPO text/figure evidence. Hip roof, east bay/portico, plan-form footprint exact. Detail: cupola correctly absent (removed); windows regular.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar models remain held and iteration continues in later rounds (fix + separate re-judge owed, spawn unavailable this run).
