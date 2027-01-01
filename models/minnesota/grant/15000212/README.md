---
nrhp_ref: '15000212'
name: Scofield, Anna J. Memorial Auditorium and Harold E. Thorson Memorial Library
state: minnesota
county: grant
city: Elbow Lake
address: 117 Central Ave., N.
gers_id: e814b342-33aa-49ae-8042-f5d9406744b3
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; identity_held: merged footprint original+1977 addition, score
  7.3'
lon: -95.97624127
lat: 45.99382742
eave_height_m: 8.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000212.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000212.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000212
sculpt: sculpt.py
anchor:
  lon: -95.97624127
  lat: 45.99382742
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001b000000216239f878fe57c01743de173cff4640e58b07a579fe57c058045a153cff4640398a62a879fe57c075a103dc3dff46408b96f2107cfe57c01066c9d23dff46403898970d7cfe57c08888f60c3cff4640fc7c4a847cfe57c05e09490b3cff4640a87eef807cfe57c053a97e4a3aff4640aff9a70a7cfe57c07d282c4c3aff4640a9ddaf027cfe57c00e7ff21c36ff46406dc262797cfe57c0e4ff441b36ff4640e42373767cfe57c080f854a934ff4640ea9e2b007cfe57c0aa7702ab34ff46402644aff57bfe57c0d065c5cb2eff4640f64ce5a37bfe57c065259ccc2eff4640380e61a17bfe57c0a71a62612dff46409da5bff27bfe57c0125b8b602dff4640b5e78dee7bfe57c085926ef02aff464069cc7fa378fe57c0a90c2dfc2aff464016e52db278fe57c0fe4d83fd32ff46404594409479fe57c03f0ffffa32ff464098929b9779fe57c07af365b334ff4640d468cdea78fe57c03832eab534ff46405d07bded78fe57c04364a25236ff46407baa9e2779fe57c0afa4cb5136ff4640b6662b2f79fe57c09b9dfb613aff4640ce63def478fe57c0305dd2623aff4640216239f878fe57c01743de173cff4640
  bbox:
  - -95.9763499
  - 45.9934979
  - -95.9761132
  - 45.9940753
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality
    noted, iteration continues; identity_held: merged footprint original+1977 addition,
    score 7.3'
  sculptor_agent: mn1 sculptor tranche (2026-12-31 earlier run; agent id not recorded)
  judge_agent: 2e002fcd-8d9c-4aed-bac0-857bf55df454 (coordinator, did not sculpt;
    spawn unavailable)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 15000212 — Scofield, Anna J. Memorial Auditorium and Harold E. Thorson Memorial Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Section 7 continuation read; Figures 1-4 in Text PDF viewed (Photos PDF is 1-page stub). 1934 tan brick/Bedford stone, 119x54ft, flat roof, central block + wings, projecting arched entry bays, stone bands/coping, north ribbon window; 1977 south addition non-contributing. Mapillary not used — NPS text/photos were sufficient.

## Match decision

Chosen GERS `e814b342-33aa-49ae-8042-f5d9406744b3` v2, score 7.3, dist 32.7 m,
area 925.4 m², sources OpenStreetMap, Microsoft ML Buildings.
(identity held, merged footprint): 'Elbow Lake Library' candidate
32.7m E, score 7.3, 925.4m2, 18.3x63.8m = original + 1977 south addition
merged; nearest Hans House/Farm and Home Oil west across Central Ave
rejected by name/side-of-street/size. Original modelled in north 36.3m of
footprint (centre offset CU=+9.2m north of anchor), addition not modelled.
Anchor = footprint ring vertex-mean (-95.97624127, 45.99382742), never the NRHP point
(-95.97673899999995, 45.99368300000003). Model centre offset CU=9.2 m, CV=-0.5 m
from anchor in the u/v frame (u at 90.0°).

## Model / stages / palette / heights

1. Massing: footprint-rooted 36.3×16.5 m model on footprint axes
   (u at 90.0°), roof/tower/parapet massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/brackets/steps, signs as
   documented; lettering not modelled.

Heights eave 8.2 m / total 8.6 m — Central block eave 8.2m/coping 8.6m, wings 6.4m, from Figures 1-2 proportion (basement+auditorium).
Palette WALL [0.72, 0.62, 0.48, 1], ROOF [0.42, 0.42, 0.42, 1], ACCENT [0.2, 0.24, 0.26, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations
follow the documented rhythm.

## Judge reviews

# Judge review — grant 15000212

Judge: coordinator agent 2e002fcd-8d9c-4aed-bac0-857bf55df454 (did not sculpt this building; sculptor was an earlier mn-tranche agent, id not recorded). Independent of sculptor; subagent spawn was unavailable this run, so one coordinator judged all 38 — labelled honestly, not six separate judges.
Evidence: nomination text/photos in cache (or text-only/not-digitized as noted in README), building README match decision, render of candidate.gltf compared with photo/text.

Scores: 3/2.5/2.5/3/2 = 2.60
Verdict: HELD
Largest discrepancy: merged footprint includes 1977 south addition; arched entry bays/ribbon window weak
footprintProblem: too-big

Critique: Text/figures only (Photos stub). Flat-roof central block+wings and tan brick plausible; openings sparse/irregular. Detail: stone bands hinted, signage not modelled.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar models remain held and iteration continues in later rounds (fix + separate re-judge owed, spawn unavailable this run).
