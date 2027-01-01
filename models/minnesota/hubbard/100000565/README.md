---
nrhp_ref: '100000565'
name: Consolidated School District No. 22
state: minnesota
county: hubbard
city: Helga Township
address: 25895 Cty. Rd. 9
gers_id: 41011045-376f-400a-af42-263c284fa60d
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -94.82258329999999
lat: 47.36642235
eave_height_m: 7.0
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100000565.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100000565.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100000565
sculpt: sculpt.py
anchor:
  lon: -94.82258329999999
  lat: 47.36642235
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000fade9513a3b457c0446b459be3ae474029047289a3b457c0f9a067b3eaae474033ff4355a7b457c0be5aa43feaae474004da67dfa6b457c009258227e3ae4740fade9513a3b457c0446b459be3ae4740
  bbox:
  - -94.8227132
  - 47.3663072
  - -94.8224534
  - 47.3665375
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: mn4 sculptor tranche (2026-12-31 earlier run; agent id not recorded)
  judge_agent: 2e002fcd-8d9c-4aed-bac0-857bf55df454 (coordinator, did not sculpt;
    spawn unavailable)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100000565 — Consolidated School District No. 22

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1918 two-story 70x50ft Prairie School, Kragstone stucco now painted white, hipped asphalt roof, concrete foundation, west main entrance with concrete steps, double doors, shingle vestibule and 'Nary School' sign, two tall stair windows above, banks of large 44x102in windows flanking entrance, east single-door entrance with later wood porch, north/south single tall windows per floor (south extra pair + 1944 fire-exit door), chimneys/vents removed above roof by 2016. NPS Text PDF (57pp) read; Photos PDF not digitized (1965-byte placeholder), photo descriptions in text used.

## Match decision

Chosen GERS `41011045-376f-400a-af42-263c284fa60d` v2, score 90.0, dist 0.0 m,
area 424.4 m², sources OpenStreetMap, Microsoft ML Buildings. score 90.0 point-in-footprint, margin 71.8 over 97.4m2 neighbour; 24.0x17.5m footprint vs documented 70x50ft (21.3x15.2m) - somewhat larger, orientation (long N-S, west front) converges. Identity confident.
Anchor = footprint ring vertex-mean (-94.82258329999999, 47.36642235), never the NRHP point
(-94.82263332099996, 47.36644702900003).

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at 95.1°, U (-12, 12), V (-8.75, 8.75)), roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or flagged inference).
3. Refinement: bands/cornices, chimneys, porch/pavilion/steps, signage bands as documented; lettering not modelled.

Heights eave 7.0 m / total 9.2 m. Eave 7.0/total 9.2m from two-story form + Overture height 6.92m (eave approx).
Gaps/inference are flagged in held_reason and evidence above; unseen elevations follow the documented rhythm.

## Judge reviews

# Judge review — hubbard 100000565

Judge: coordinator agent 2e002fcd-8d9c-4aed-bac0-857bf55df454 (did not sculpt this building; sculptor was an earlier mn-tranche agent, id not recorded). Independent of sculptor; subagent spawn was unavailable this run, so one coordinator judged all 38 — labelled honestly, not six separate judges.
Evidence: nomination text/photos in cache (or text-only/not-digitized as noted in README), building README match decision, render of candidate.gltf compared with photo/text.

Scores: 3/2.5/2/3/2.5 = 2.60
Verdict: HELD
Largest discrepancy: text-only evidence; entrance vestibule/sign and window banks weak, footprint larger than 70x50ft
footprintProblem: too-big

Critique: Hip-roof 2-story block, pale stucco plausible. Detail: Nary School sign absent; openings irregular.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar models remain held and iteration continues in later rounds (fix + separate re-judge owed, spawn unavailable this run).
