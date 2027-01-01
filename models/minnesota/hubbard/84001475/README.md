---
nrhp_ref: '84001475'
name: Hubbard County Courthouse
state: minnesota
county: hubbard
city: Park Rapids
address: 3rd and Court Sts.
gers_id: 24624ea7-d0e7-4a5f-8e7f-de3a8ab12b4d
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.063800075
lat: 46.9199961
eave_height_m: 8.3
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84001475.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84001475.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84001475
sculpt: sculpt.py
anchor:
  lon: -95.063800075
  lat: 46.9199961
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001a18795913c457c07bff7ae0be754740cc35165e13c457c000b10001c6754740bf05234017c457c018f3cefcc5754740d647f13b17c457c0924149dcbe7547401a18795913c457c07bff7ae0be754740
  bbox:
  - -95.0639191
  - 46.9198871
  - -95.063681
  - 46.9201051
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 2.5
  - 2.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: mn4 sculptor tranche (2026-12-31 earlier run; agent id not recorded)
  judge_agent: 2e002fcd-8d9c-4aed-bac0-857bf55df454 (coordinator, did not sculpt;
    spawn unavailable)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84001475 — Hubbard County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1900 two-story red brick courthouse on raised stone foundation (1900 cornerstone), basement+first rectangular windows, second-level arched-transom windows, slightly projecting center-bay pavilion with pediment+oculus on each facade, front pavilion paired pilasters, arched second window and main entrance, hipped roof (large cupola removed), small one-story concrete-block boiler room at rear. Section 7 + Photos viewed (NW/SE perspectives). Now Hubbard County Historical Museum.

## Match decision

Chosen GERS `24624ea7-d0e7-4a5f-8e7f-de3a8ab12b4d` v2, score 106.7, dist 0.0 m,
area 436.5 m², sources OpenStreetMap, Microsoft ML Buildings. score 106.7 point-in-footprint, name-sim 'Hubbard County Historical Museum', margin 66.2; 24.0x18.0m/436.5m2, Overture height 10.25m. Identity confident; large government-center/sheriff neighbours explicitly rejected.
Anchor = footprint ring vertex-mean (-95.063800075, 46.9199961), never the NRHP point
(-95.06385876699994, 46.91993571300003).

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at 90.2°, U (-12, 12), V (-9, 9)), roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or flagged inference).
3. Refinement: bands/cornices, chimneys, porch/pavilion/steps, signage bands as documented; lettering not modelled.

Heights eave 8.3 m / total 10.4 m. Eave 8.3/total 10.4m from photos + Overture height 10.25m.
Gaps/inference are flagged in held_reason and evidence above; unseen elevations follow the documented rhythm.

## Judge reviews

# Judge review — hubbard 84001475

Judge: coordinator agent 2e002fcd-8d9c-4aed-bac0-857bf55df454 (did not sculpt this building; sculptor was an earlier mn-tranche agent, id not recorded). Independent of sculptor; subagent spawn was unavailable this run, so one coordinator judged all 38 — labelled honestly, not six separate judges.
Evidence: nomination text/photos in cache (or text-only/not-digitized as noted in README), building README match decision, render of candidate.gltf compared with photo/text.

Scores: 3.5/3/2.5/2/4 = 3.00
Verdict: HELD
Largest discrepancy: brick/stone base rendered beige; pediment/entry weak
footprintProblem: none

Critique: Hip roof, arched 2nd-floor openings, footprint confident. Detail: windows regular, cornice thin.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar models remain held and iteration continues in later rounds (fix + separate re-judge owed, spawn unavailable this run).
