---
nrhp_ref: '100005247'
name: Thief River Falls Auditorium and Municipal Building
state: minnesota
county: pennington
city: Thief River Falls
address: 123 Main Ave. North
gers_id: a0568842-06fd-46fc-aad9-89252258e096
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -96.18200024999999
lat: 48.1178341
eave_height_m: 7.6
total_height_m: 8.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005247.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005247.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005247
sculpt: sculpt.py
anchor:
  lon: -96.18200024999999
  lat: 48.1178341
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003c612e4ea10b58c0ca20d2ca180f4840e4107173aa0b58c0d658c2da180f4840556d927aaa0b58c0bbb95395110f4840adbd4f55a10b58c0b0816385110f48403c612e4ea10b58c0ca20d2ca180f4840
  bbox:
  - -96.1822802
  - 48.1177222
  - -96.1817203
  - 48.117946
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.3
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.0
  - 1.5
  - 2.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 2.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: mn4 sculptor tranche (2026-12-31 earlier run; agent id not recorded)
  judge_agent: 2e002fcd-8d9c-4aed-bac0-857bf55df454 (coordinator, did not sculpt;
    spawn unavailable)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100005247 — Thief River Falls Auditorium and Municipal Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

WEAK EVIDENCE: NPS Text+Photos PDFs not digitized (1965-byte placeholders); MN SHPO nomination PDF link dead (404); Mapillary panoramas none within 300m. Secondary sources: City Auditorium dedicated Feb 1934 (predecessor burned 1933), basement+ground+second floor with balcony/gym/stage, SW corner of Second St/Main Ave, county-owned, demolition debated 2023-24. Exterior form inferred: large rectangular brick municipal/auditorium block, flat parapet roof, tall auditorium windows, east Main Ave entrance. All facade detail flagged inference.

## Match decision

Chosen GERS `a0568842-06fd-46fc-aad9-89252258e096` v2, score 109.6, dist 0.0 m,
area 1026.1 m², sources OpenStreetMap, Microsoft ML Buildings. score 109.6 point-in-footprint, name-sim 0.79 'Auditorium and Municipal Building', margin 79.6; 41.5x24.5m/1026.1m2, Overture height 7.60m. Identity confident, form evidence weak.
Anchor = footprint ring vertex-mean (-96.18200024999999, 48.1178341), never the NRHP point
(-96.18206043099997, 48.117857978000075).

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at -0.3°, U (-20.75, 20.75), V (-12.25, 12.25)), roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or flagged inference).
3. Refinement: bands/cornices, chimneys, porch/pavilion/steps, signage bands as documented; lettering not modelled.

Heights eave 7.6 m / total 8.1 m. Eave/total 7.6/8.1m from Overture height 7.60m + parapet.
Gaps/inference are flagged in held_reason and evidence above; unseen elevations follow the documented rhythm.

## Judge reviews

# Judge review — pennington 100005247

Judge: coordinator agent 2e002fcd-8d9c-4aed-bac0-857bf55df454 (did not sculpt this building; sculptor was an earlier mn-tranche agent, id not recorded). Independent of sculptor; subagent spawn was unavailable this run, so one coordinator judged all 38 — labelled honestly, not six separate judges.
Evidence: nomination text/photos in cache (or text-only/not-digitized as noted in README), building README match decision, render of candidate.gltf compared with photo/text.

Scores: 2.5/2/1.5/2/3.5 = 2.30
Verdict: HELD
Largest discrepancy: facade entirely inferred (nomination not digitized); flat block generic
footprintProblem: none

Critique: Footprint/name confident, form evidence weak - held for evidence, not identity. Detail: signage/entrance inferred.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar models remain held and iteration continues in later rounds (fix + separate re-judge owed, spawn unavailable this run).
