---
nrhp_ref: '79001250'
name: Moser, Louis J., House
state: minnesota
county: hubbard
city: Nevis
address: Off CR 90
gers_id: 9b6f2422-3bd3-4888-aba8-db2b845a8697
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 2.1, verdict HELD); ships with quality noted,
  iteration continues; identity_held: assumptive match among similar cabins'
lon: -94.90099649999999
lat: 47.0686075
eave_height_m: 2.7
total_height_m: 4.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001250.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001250.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001250
sculpt: sculpt.py
anchor:
  lon: -94.90099649999999
  lat: 47.0686075
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a8514832abb957c07c4276dec688474015562aa8a8b957c07c4276dec688474015562aa8a8b957c028806264c9884740a8514832abb957c028806264c9884740a8514832abb957c07c4276dec6884740
  bbox:
  - -94.901074
  - 47.068569
  - -94.900919
  - 47.068646
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.1
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.0
  - 2.0
  - 2.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.1, verdict HELD); ships with quality
    noted, iteration continues; identity_held: assumptive match among similar cabins'
  sculptor_agent: mn4 sculptor tranche (2026-12-31 earlier run; agent id not recorded)
  judge_agent: 2e002fcd-8d9c-4aed-bac0-857bf55df454 (coordinator, did not sculpt;
    spawn unavailable)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79001250 — Moser, Louis J., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

ca.1907 one-story vertical-log homestead 16x24ft (conifer logs 7-10in, cement chinking), wood-frame addition 12x18ft butted to north wall with asphalt composition siding, porch attached, asphalt shingle roof (orig. cedar), south facade long elevation, west gable elevation with door+window, deteriorated east/south logs. Section 7 + Photos viewed (south facade, SW/SE/NE perspectives, west elevation).

## Match decision

Chosen GERS `9b6f2422-3bd3-4888-aba8-db2b845a8697` v4, score 36.9, dist 3.1 m,
area 100.8 m², sources Microsoft ML Buildings. score 36.9, dist 3.1m, margin 8.2 over complex 235.7m2 candidate; chosen 11.8x8.5m/100.8m2, Overture height 4.19m fits one-story gable, E-W long axis converges, but footprint larger than documented log+addition (~55m2) - ML footprint likely merged porch/addition. identity_held: assumptive nearest, several similar resort cabins nearby.
Anchor = footprint ring vertex-mean (-94.90099649999999, 47.0686075), never the NRHP point
(-94.90099863399996, 47.06854111000007).

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at 0.0°, U (-5.9, 5.9), V (-4.25, 4.25)), roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or flagged inference).
3. Refinement: bands/cornices, chimneys, porch/pavilion/steps, signage bands as documented; lettering not modelled.

Heights eave 2.7 m / total 4.3 m. Eave 2.7/total 4.3m from photos + Overture height 4.19m.
Gaps/inference are flagged in held_reason and evidence above; unseen elevations follow the documented rhythm.

## Judge reviews

# Judge review — hubbard 79001250

Judge: coordinator agent 2e002fcd-8d9c-4aed-bac0-857bf55df454 (did not sculpt this building; sculptor was an earlier mn-tranche agent, id not recorded). Independent of sculptor; subagent spawn was unavailable this run, so one coordinator judged all 38 — labelled honestly, not six separate judges.
Evidence: nomination text/photos in cache (or text-only/not-digitized as noted in README), building README match decision, render of candidate.gltf compared with photo/text.

Scores: 2.5/2/2/2/2 = 2.10
Verdict: HELD
Largest discrepancy: floating window artifact and dark log walls rendered beige; assumptive match among cabins
footprintProblem: too-big

Critique: Gable/porch masses present. Detail: regression - detached window plane must be removed.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar models remain held and iteration continues in later rounds (fix + separate re-judge owed, spawn unavailable this run).
