---
nrhp_ref: '86003604'
name: Moore, George M., Farmstead
state: minnesota
county: jackson
city: Jackson
address: Off Co. Hwy. 4
gers_id: 367368d2-537c-49e4-9999-b9816b91c384
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 2.3, verdict HELD); ships with quality noted,
  iteration continues; identity_held: reassigned house candidate score 8.2'
lon: -95.0790449
lat: 43.51489902
eave_height_m: 4.4
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003604.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003604.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003604
sculpt: sculpt.py
anchor:
  lon: -95.0790449
  lat: 43.51489902
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e0f192a410c557c06dca15dee5c145406480fa850dc557c0310e89d6e5c1454052431b800dc557c0cff3a78deac14540ceb4b39e10c557c0a06f0b96eac14540e0f192a410c557c06dca15dee5c14540
  bbox:
  - -95.0791408
  - 43.5148266
  - -95.078949
  - 43.5149715
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.3
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.0
  - 2.0
  - 2.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.3, verdict HELD); ships with quality
    noted, iteration continues; identity_held: reassigned house candidate score 8.2'
  sculptor_agent: mn6 sculptor tranche (2026-12-31 earlier run; agent id not recorded)
  judge_agent: 2e002fcd-8d9c-4aed-bac0-857bf55df454 (coordinator, did not sculpt;
    spawn unavailable)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86003604 — Moore, George M., Farmstead

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1917 Craftsman Moorland house (main of house+office+garage): large gable-roofed stucco bungalow, heavy thatch-simulating roofline, deep south porch under main roof on square stone piers forming porte cochere at SW, gable+shed dormers south, gable dormer north, 6/1 sash, mock half-timbering, shallow east bay, exterior granite chimneys east+west, asphalt shingle roof. Photo p.1 viewed (office foreground right, house centre). Office/garage not modelled (matched main building only).

## Match decision

Chosen GERS `367368d2-537c-49e4-9999-b9816b91c384` v4, score 8.2, dist 31.8 m,
area 246.2 m², sources Microsoft ML Buildings. REASSIGNED: top candidate a927e437 (score35.5,4.5m,82.1m2) is the small office SW of house per layout; garage candidate d55a0055 north; chosen house 367368d2 score 8.2, dist 31.8m, area 246.2m2, 15.4x15.9m - large 5-bedroom bungalow size/layout convergence. identity_held.
Anchor = footprint ring vertex-mean (-95.07904490, 43.51489902), never the NRHP point
(-95.07950506599997, 43.514719831000036).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0.0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps/signage masses as documented; lettering not modelled.

Heights eave 4.4 m / total 7.6 m from nomination form and
photo proportion. Gaps/inference: Identity reassigned from top candidate (office) to house by size/layout - flag for judge/coordinator; porch/porte-cochere extent within square footprint inferred; dormer forms simplified. Unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — jackson 86003604

Judge: coordinator agent 2e002fcd-8d9c-4aed-bac0-857bf55df454 (did not sculpt this building; sculptor was an earlier mn-tranche agent, id not recorded). Independent of sculptor; subagent spawn was unavailable this run, so one coordinator judged all 38 — labelled honestly, not six separate judges.
Evidence: nomination text/photos in cache (or text-only/not-digitized as noted in README), building README match decision, render of candidate.gltf compared with photo/text.

Scores: 2.5/2/2/2.5/2.5 = 2.30
Verdict: HELD
Largest discrepancy: reassigned house identity held; porch pillars oversized, farmstead buildings unmodelled
footprintProblem: unsure-match

Critique: Bungalow roof/dormers/chimneys present. Detail: porch scale regression vs photo.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar models remain held and iteration continues in later rounds (fix + separate re-judge owed, spawn unavailable this run).
