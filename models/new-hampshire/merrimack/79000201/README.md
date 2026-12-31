---
nrhp_ref: 79000201
name: Center Meetinghouse
state: new-hampshire
county: merrimack
city: Newbury
address: NH 103
gers_id: 962a0d76-25e1-466c-889a-1aa27c52971c
overture_version: 4
status: finished
lon: -72.0348208
lat: 43.321626883
eave_height_m: 6.5
total_height_m: 16.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000201.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000201.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000201
sculpt: sculpt.py
anchor:
  lon: -72.0348208
  lat: 43.321626883
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000065cf543e3a0252c09ce8a9c42ba945409a7d1ea33c0252c03d3c951d2ca94540e188a4cc3c0252c0912cbbbb29a94540ad9bf7a4380252c0c1f80e2329a9454013921678380252c090b0b9b42ba9454012d1f93a3a0252c0555051f52ba9454065cf543e3a0252c09ce8a9c42ba94540
  bbox:
  - -72.0349609
  - 43.3215679
  - -72.0346966
  - 43.3216588
publishable: true
held_reason: null
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: b33a99b8-1099-4ff3-b880-e4c3a750e3f9
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79000201 — Center Meetinghouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Center Meetinghouse: rectangular gabled facade, 2-story central projecting pavilion, two doors louvered fans, rectangular windows above, louvered fan tympanum, flanking large windows louvered fans/blinds echoed 3 per side, decorative bracketed cornice, 2-stage square tower round-headed louvered windows, open belfry balustrade, domed roof. Photo 1 viewed (pavilion+tower).

## Match decision

Identity: assumptive identity_held. Nearest 962a0d76 32.8m 171m2 20.7x8.9m meetinghouse-scale at NH103/103A junction; REJECTED 35d3755e Newbury Town Offices 539m2. 25-50m with size/form/road convergence, assumptive identity_held.
Chosen GERS `962a0d76-25e1-466c-889a-1aa27c52971c` v4, score 7.2, dist 32.8 m, area 171.1 m².
Anchor = footprint ring vertex-mean (-72.034820800, 43.321626883), never the NRHP point [-72.03505634699997, 43.321297241000025].

## Model / stages / heights

1. Massing: footprint-rooted blocks/roof form per nomination (u at -6°).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps as documented; lettering not modelled.

Heights eave 6.5 m / total 16.0 m from nomination form, stated
dimensions and photo proportion. Unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos sufficient (or text-only where noted).

## Judge reviews

# Judge review — 79000201 Center Meetinghouse
Judge agent: faf2562c-5b61-4729-bcad-e346b41dab20 (separate judge)
Scores: M/O/F/Mat/FP = 4/4/3/4/3 = 3.60
Final scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Replace pointed cone with domed belfry roof plus balustrades, and pull pavilion within footprint / verify assumptive identity (32.8 m, no name).
footprintProblem: unsure-match
Rectangular gabled meetinghouse, 2-storey central pavilion with two doors and tympanum fan, flanking large arched windows echoed 3 per side, bracketed cornice: all present and regular.
Two-stage square tower with round-headed louvres and open belfry reads correctly, but cap is a cone, not the documented domed roof, and belfry/dome balustrades are missing.
Pavilion projects beyond the 8.9 m-deep footprint (model depth 10.3 m).
White clapboard/dark roof correct; match is assumptive by size/road convergence only, hence footprint fit capped at 3.
