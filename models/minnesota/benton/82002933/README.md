---
nrhp_ref: '82002933'
name: Esselman Brothers General Store
state: minnesota
county: benton
city: Rice
address: Co. Hwys. 1 and 13
gers_id: 466d9160-ee68-4f1e-b342-329233d43b35
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -94.11069328
lat: 45.71335548
eave_height_m: 6.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002933.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002933.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002933
sculpt: sculpt.py
anchor:
  lon: -94.11069328
  lat: 45.71335548
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000036afeaac168757c0566bbccf4cdb4640fc9f0d0a148757c032f1fdc34cdb464019e7cafb138757c029a61cdd52db464054f6a79e168757c04d20dbe852db464036afeaac168757c0566bbccf4cdb4640
  bbox:
  - -94.110759
  - 45.7132802
  - -94.1105947
  - 45.7134677
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 2.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: mn3 sculptor tranche (2026-12-31 earlier run; agent id not recorded)
  judge_agent: 2e002fcd-8d9c-4aed-bac0-857bf55df454 (coordinator, did not sculpt;
    spawn unavailable)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002933 — Esselman Brothers General Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (nomination description read; Photos PDF viewed)

1897 rectangular two-story gable-roofed store, clapboard painted green; single-story additions flank both sides (east addition originally family quarters, central entrance flanked by double-hung windows); double-hung windows all sides, small evenly spaced windows near roofline on sides; front recessed central doorway, large glass windows, false front above each addition, concrete platform with tin awning across front (c.1935). Photo 1 viewed: front south, gable front, awning, platform, chimney on side slope.

Evidence quality: NPS Text + Photos PDFs fetched to cache-mn3 and read/viewed
(Section 7/description text extracted, photo pages rendered and viewed).
Mapillary not used — NPS text/photos were sufficient for form; colours from
nomination text where stated, otherwise photo tone/inference flagged below.

## Match decision

Chosen score 39.4, dist 0.6 m, area 259.0 m2, 12.5x20.6 m. Explicitly rejected second candidate score 37.1 area 752.3 m2 (29x40 m complex east of store, merged/oversize, exceeds 60x80 ft legal parcel); size convergence favours chosen despite small score margin 2.3. Identity confidence moderate-high, flag margin.
Chosen GERS `466d9160-ee68-4f1e-b342-329233d43b35` v4, score 39.4, dist 0.6 m,
area 259.0 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-94.11069328, 45.71335548), never the NRHP point
(-94.11058850399996, 45.71339520600003).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses on footprint axes (u at 0.0°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per description/photos.
3. Refinement: bands/cornices, chimneys, porch/awning/steps, signs/crosses/
   statue as documented; lettering not modelled.

Heights eave 6.2 m / total 8.8 m from nomination description and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.25, 0.38, 0.28, 1] /
ROOF [0.22, 0.23, 0.24, 1] / ACCENT [0.14, 0.17, 0.18, 1], texture clapboard.
Gaps/inference are flagged in held_reason and match decision above; unseen
elevations follow the documented rhythm.

## Judge reviews

# Judge review — benton 82002933

Judge: coordinator agent 2e002fcd-8d9c-4aed-bac0-857bf55df454 (did not sculpt this building; sculptor was an earlier mn-tranche agent, id not recorded). Independent of sculptor; subagent spawn was unavailable this run, so one coordinator judged all 38 — labelled honestly, not six separate judges.
Evidence: nomination text/photos in cache (or text-only/not-digitized as noted in README), building README match decision, render of candidate.gltf compared with photo/text.

Scores: 3.5/3/3/2/3 = 2.90
Verdict: HELD
Largest discrepancy: dark wood store rendered beige; porch/storefront detail thin
footprintProblem: none

Critique: Gable store + shed porch + side wing readable. Detail: signage/gas pumps not modelled (correctly minor), windows regular-ish.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar models remain held and iteration continues in later rounds (fix + separate re-judge owed, spawn unavailable this run).
