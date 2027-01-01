---
nrhp_ref: '95000852'
name: Minneapolis St. Paul and Sault Ste. Marie Depot
state: minnesota
county: pennington
city: Thief River Falls
address: Jct. of Third St. and Atlantic Ave.
gers_id: aa015045-9c6f-4795-b4d6-e2924c0d2136
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -96.17621097142857
lat: 48.11940847142857
eave_height_m: 7.4
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000852.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000852.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000852
sculpt: sculpt.py
anchor:
  lon: -96.17621097142857
  lat: 48.11940847142857
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f00000065e99ed0460b58c0c662e5e14e0f4840769373bd480b58c0196140e54e0f484093f139c1480b58c0339b11ef4a0f48402e85515a490b58c0c85ae8ef4a0f4840c344285b490b58c07b7b212e4a0f48403b7e5ea7470b58c0bc3c9d2b4a0f4840171ba9ad470b58c007639f5b430f4840e2218c9f460b58c049241b59430f48400ba139a1460b58c020216f5e410f48402aa67796450b58c0f6a1c15c410f48400027ca94450b58c01fa56d57430f48406c0e6b85440b58c0f525c055430f48401e15ff77440b58c0a1246e5f510f4840a6aa1ace460b58c089e29f63510f484065e99ed0460b58c0c662e5e14e0f4840
  bbox:
  - -96.1763523
  - 48.1191822
  - -96.176054
  - 48.1196713
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.5
  - 2.0
  - 2.0
  footprint_fit: 2.0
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

# 95000852 — Minneapolis St. Paul and Sault Ste. Marie Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1913-14 Soo Line depot, two-story Flemish brick 140x50ft overall, steep gambrel roofs copper panels vertical sides/green asphalt slopes, limestone string courses/sills/coping, diamond finials, south facade offset double doorway with porte-cochere on battered brick columns, 'Thief River Falls' limestone panel, four 3-over-1 second windows in gable, shed dormers, east facade two-story five-sided bay, six second + eight first 3-over-1 windows, large brackets, stepped-parapet one-story addition north end, single-story 25x80ft baggage/express wing parallel to tracks off north/east with low gable copper roof, chimney, paired windows/doors, north gable like south, west facade two gable ends. Section 7 + Photos viewed (south, west, east/track sides). Now City Hall.

## Match decision

Chosen GERS `aa015045-9c6f-4795-b4d6-e2924c0d2136` v2, score 90.0, dist 0.0 m,
area 771.4 m², sources OpenStreetMap, Microsoft ML Buildings. score 90.0 point-in-footprint, margin 85.1; footprint 771.4m2 named 'City Hall', complex L/merged outline (main block + east strip, later city-hall additions). Modelled historic main block + baggage wing within outline; identity confident, footprint complex/too-big.
Anchor = footprint ring vertex-mean (-96.17621097142857, 48.11940847142857), never the NRHP point
(-96.17615852399996, 48.11940953000004).

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at 89.7°, U (-23, 19), V (-2.5, 10.5)), roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or flagged inference).
3. Refinement: bands/cornices, chimneys, porch/pavilion/steps, signage bands as documented; lettering not modelled.

Heights eave 7.4 m / total 10.6 m. Eave 7.4/total 10.6m from two-story gambrel photo proportion; Overture height 7.57m approx eave.
Gaps/inference are flagged in held_reason and evidence above; unseen elevations follow the documented rhythm.

## Judge reviews

# Judge review — pennington 95000852

Judge: coordinator agent 2e002fcd-8d9c-4aed-bac0-857bf55df454 (did not sculpt this building; sculptor was an earlier mn-tranche agent, id not recorded). Independent of sculptor; subagent spawn was unavailable this run, so one coordinator judged all 38 — labelled honestly, not six separate judges.
Evidence: nomination text/photos in cache (or text-only/not-digitized as noted in README), building README match decision, render of candidate.gltf compared with photo/text.

Scores: 3/2/2.5/2/2 = 2.30
Verdict: HELD
Largest discrepancy: merged City Hall footprint; depot porch/gables weak
footprintProblem: too-big

Critique: Long depot masses/porch present. Detail: signage absent, openings sparse.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar models remain held and iteration continues in later rounds (fix + separate re-judge owed, spawn unavailable this run).
