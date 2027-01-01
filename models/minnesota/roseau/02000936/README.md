---
nrhp_ref: 02000936
name: Lodge Boleslav Jablonsky No. 219
state: minnesota
county: roseau
city: Poplar Grove
address: 30033 110th St.
gers_id: b1a1374a-9e60-49ad-a8ae-9af56a59c58d
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.9494797
lat: 48.555642
eave_height_m: 3.6
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000936.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000936.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000936
sculpt: sculpt.py
anchor:
  lon: -95.9494797
  lat: 48.555642
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c0ca468cc3fc57c0483dfa15214748408364a659c5fc57c09c3b551921474840a1c26c5dc5fc57c063bf828f1c474840dd280d90c3fc57c0a480fe8c1c474840c0ca468cc3fc57c0483dfa1521474840
  bbox:
  - -95.9495462
  - 48.5555588
  - -95.9494353
  - 48.5556976
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: mn5 sculptor tranche (2026-12-31 earlier run; agent id not recorded)
  judge_agent: 2e002fcd-8d9c-4aed-bac0-857bf55df454 (coordinator, did not sculpt;
    spawn unavailable)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02000936 — Lodge Boleslav Jablonsky No. 219

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1916 Czech lodge hall, 27x44ft single-story wood frame on poured concrete, painted white, lap siding (drop siding on porch): 8ft-square enclosed entrance porch on south end with ticket booth right of offset door, three-bay hall/auditorium, kitchen/stage at north end, south wall extended vertically beyond the lower gable roof edges as a rectangular false front with simple cornice and sign 'Z.C.B.J. Hall Lodge No. 219' above the porch, double-hung wood windows, asphalt-shingle roof, brick chimney along north wall. Nomination photos (south front and side) viewed.

## Match decision

Chosen GERS `b1a1374a-9e60-49ad-a8ae-9af56a59c58d` v4, score 90.0, dist 0.0 m,
area 125.1 m², sources Microsoft ML Buildings. Score 90.0 point-in-footprint, area 125.1m2, sole candidate; footprint 8.2x15.3m vs documented 27x44ft (8.2x13.4m) plus porch/false-front projection.
Anchor = footprint ring vertex-mean (-95.9494797, 48.555642), never the NRHP point
(-95.94949528699999, 48.555690139000035).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°, u -4.9..3.3 m, v -9.2..6.1 m about anchor), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented; lettering not modelled.

Heights eave 3.6 m / total 6.8 m from nomination form, documented
dimensions and photo proportion. Gaps/inference: North kitchen/stage roof form from side photo (lower hip), sign lettering not modelled, porch offset simplified. Unseen elevations
follow the documented rhythm. Mapillary not used — nomination evidence was sufficient.

## Judge reviews

# Judge review — roseau 02000936

Judge: coordinator agent 2e002fcd-8d9c-4aed-bac0-857bf55df454 (did not sculpt this building; sculptor was an earlier mn-tranche agent, id not recorded). Independent of sculptor; subagent spawn was unavailable this run, so one coordinator judged all 38 — labelled honestly, not six separate judges.
Evidence: nomination text/photos in cache (or text-only/not-digitized as noted in README), building README match decision, render of candidate.gltf compared with photo/text.

Scores: 3.5/3/3/3/3.5 = 3.20
Verdict: HELD
Largest discrepancy: signage and false-front trim thin; near pass
footprintProblem: none

Critique: False front, entry vestibule, gable hall readable, pale siding. Detail: windows regular.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar models remain held and iteration continues in later rounds (fix + separate re-judge owed, spawn unavailable this run).
