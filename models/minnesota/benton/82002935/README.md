---
nrhp_ref: '82002935'
name: Robinson, Leonard, House
state: minnesota
county: benton
city: Sauk Rapids
address: 202 2nd Ave., S.
gers_id: 2069f152-2ba3-45f9-b34d-7c9c2a62a617
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -94.16293364
lat: 45.58793391
eave_height_m: 7.0
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002935.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002935.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002935
sculpt: sculpt.py
anchor:
  lon: -94.16293364
  lat: 45.58793391
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000e5266a696e8a57c0ff428f183dcb4640dac69fa86c8a57c04bac8c463ecb4640b0ff3a376d8a57c0fddafae93fcb46400a65e1eb6b8a57c0f7e978cc40cb4640637c98bd6c8a57c090bc732843cb46408786c5a86b8a57c0786000e143cb4640ab4203b16c8a57c088635ddc46cb46404415fe0c6f8a57c0a7b0524145cb4640399b8e006e8a57c0c631923d42cb46401477bcc96f8a57c0a94c310741cb4640e5266a696e8a57c0ff428f183dcb4640
  bbox:
  - -94.163073
  - 45.587802
  - -94.162821
  - 45.5881
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.5
  - 2.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: mn3 sculptor tranche (2026-12-31 earlier run; agent id not recorded)
  judge_agent: 2e002fcd-8d9c-4aed-bac0-857bf55df454 (coordinator, did not sculpt;
    spawn unavailable)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002935 — Robinson, Leonard, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (nomination description read; Photos PDF viewed)

1873 locally quarried granite (later stuccoed) rectangular two-story house, truncated hip roof, central gable-roofed dormer on front, truncated-hip two-story south wing (stone first level, frame second), two two-story rear additions and attached garage; quoined corners, stone lintels/slipsills, angled bay windows north/west(front)/south, principal entrance offset south on front and secondary wing entrance under simple gable awnings, double-hung windows except small arched dormer window. Photo 1 viewed: light stucco, quoins, front bay, entrance right.

Evidence quality: NPS Text + Photos PDFs fetched to cache-mn3 and read/viewed
(Section 7/description text extracted, photo pages rendered and viewed).
Mapillary not used — NPS text/photos were sufficient for form; colours from
nomination text where stated, otherwise photo tone/inference flagged below.

## Match decision

Chosen score 90.0 point-in-footprint, dist 0.0 m, area 339.4 m2; margin 76.7 over 13.3. Footprint is stepped merged plan (main+wing+rear additions+garage) on 25.5-degree axes; masses follow its steps, front at -v (west/northwest). Which step is the documented south wing is inferred; flag merged-additions footprint.
Chosen GERS `2069f152-2ba3-45f9-b34d-7c9c2a62a617` v2, score 90.0, dist 0.0 m,
area 339.4 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-94.16293364, 45.58793391), never the NRHP point
(-94.16297976699997, 45.58793939200007).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses on footprint axes (u at 25.5°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per description/photos.
3. Refinement: bands/cornices, chimneys, porch/awning/steps, signs/crosses/
   statue as documented; lettering not modelled.

Heights eave 7.0 m / total 9.4 m from nomination description and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.72, 0.68, 0.6, 1] /
ROOF [0.3, 0.28, 0.26, 1] / ACCENT [0.16, 0.18, 0.2, 1], texture stucco.
Gaps/inference are flagged in held_reason and match decision above; unseen
elevations follow the documented rhythm.

## Judge reviews

# Judge review — benton 82002935

Judge: coordinator agent 2e002fcd-8d9c-4aed-bac0-857bf55df454 (did not sculpt this building; sculptor was an earlier mn-tranche agent, id not recorded). Independent of sculptor; subagent spawn was unavailable this run, so one coordinator judged all 38 — labelled honestly, not six separate judges.
Evidence: nomination text/photos in cache (or text-only/not-digitized as noted in README), building README match decision, render of candidate.gltf compared with photo/text.

Scores: 3/2.5/2.5/2.5/2.5 = 2.60
Verdict: HELD
Largest discrepancy: merged stepped footprint incl rear additions/garage; bay window/porch weak
footprintProblem: too-big

Critique: Main house mass/quoins hinted; openings sparse. Detail: wing identity inferred.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar models remain held and iteration continues in later rounds (fix + separate re-judge owed, spawn unavailable this run).
