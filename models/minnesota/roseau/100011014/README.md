---
nrhp_ref: '100011014'
name: Roseau Memorial Arena
state: minnesota
county: roseau
city: Roseau
address: 321 2nd Avenue NW
gers_id: 72ddd75b-7d79-48e2-beda-8de05a06535e
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.7641862
lat: 48.8491194
eave_height_m: 1.5
total_height_m: 10.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011014.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011014.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011014
sculpt: sculpt.py
anchor:
  lon: -95.7641862
  lat: 48.8491194
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000279ded76e2f057c0e770adf6b06c4840093f2773e2f057c0f711ae36b56c4840d8dc2cb9e5f057c0748fb63bb56c4840617b1cbce5f057c0514f7a3ab26c4840940c4ae2f6f057c057827b54b26c48405867c6ecf6f057c0febd6fd7a66c4840136ba79ce5f057c0ce0bc1bba66c4840ae2f6d93e5f057c064eeb5fbb06c4840279ded76e2f057c0e770adf6b06c4840
  bbox:
  - -95.7650711
  - 48.8488383
  - -95.7638214
  - 48.8492808
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 2.5
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: mn5 sculptor tranche (2026-12-31 earlier run; agent id not recorded)
  judge_agent: 2e002fcd-8d9c-4aed-bac0-857bf55df454 (coordinator, did not sculpt;
    spawn unavailable)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100011014 — Roseau Memorial Arena

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1949 hockey arena (1955 warming-house addition east, 1989 west extension): rink block rectangular 123ft wide, 216ft originally / 256ft now, single-story barrel vault on 35ft-high pine glulam arches with pine purlin decking, concrete buttress foundations 8ft apart, 5ft concrete curtain wall, steel-panel end walls (west end: double door south, rollup door centre, single door north, two vents), north/south elevations with two double-entry doors each and brown rusticated-block knee wall; warming house roughly 50x100ft, two stories, painted concrete block with rusticated knee wall, wood-framed steel-clad front-gabled roof (mid-1980s), ventilation opening and 'Roseau Memorial Arena' metal-letter signage in gable, four glass-block windows second floor, paired metal entry doors via concrete steps with shallow gabled portico, two square glass-block windows south. NPS PDFs not digitized (placeholder PNG); Minnesota SHPO nomination form read via mn.gov.

## Match decision

Chosen GERS `72ddd75b-7d79-48e2-beda-8de05a06535e` v1, score 110.0, dist 0.0 m,
area 3233.6 m², sources OpenStreetMap. Score 110.0 point-in-footprint, name 'Memorial Arena', area 3233.6m2. Not merged with the North Rink: that is the separate candidate immediately north (3256.8m2, score 7.9). Main rectangle 77.4x38.9m matches the documented 256x123ft (78x37.5m) rink block; the northeast tab (14.1x14.4m) is modelled as the two-story warming-house/entrance block, though the nomination gives the warming house as 50x100ft on the east side, so the tab likely also absorbs the 1965 north lobby/connectors - footprint-shape flag.
Anchor = footprint ring vertex-mean (-95.7641862, 48.8491194), never the NRHP point
(-95.76455544999999, 48.84900370500003).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°, u -64.8..26.7 m, v -31.1..17.8 m about anchor), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented; lettering not modelled.

Heights eave 1.5 m / total 10.7 m from nomination form, documented
dimensions and photo proportion. Gaps/inference: Warming-house tab interpretation (see match), barrel vault segmented, end-wall arch stepped, signage as band (lettering not modelled), roof membrane/shingle split not modelled. Unseen elevations
follow the documented rhythm. Mapillary not used — nomination evidence was sufficient.

## Judge reviews

# Judge review — roseau 100011014

Judge: coordinator agent 2e002fcd-8d9c-4aed-bac0-857bf55df454 (did not sculpt this building; sculptor was an earlier mn-tranche agent, id not recorded). Independent of sculptor; subagent spawn was unavailable this run, so one coordinator judged all 38 — labelled honestly, not six separate judges.
Evidence: nomination text/photos in cache (or text-only/not-digitized as noted in README), building README match decision, render of candidate.gltf compared with photo/text.

Scores: 4/2.5/3/3/3 = 3.10
Verdict: HELD
Largest discrepancy: warming-house tab absorbs lobby/connectors; entrance/glass-block detail thin
footprintProblem: wrong-shape

Critique: Barrel vault arena silhouette excellent, footprint dimensions converge. Detail: signage band only.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar models remain held and iteration continues in later rounds (fix + separate re-judge owed, spawn unavailable this run).
