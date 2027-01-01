---
nrhp_ref: '84001488'
name: Mahnomen County Courthouse
state: minnesota
county: mahnomen
city: Mahnomen
address: 311 N. Main St.
gers_id: f8de17b2-f915-4946-8a35-fbb19fc50f02
overture_version: 2
status: held
held_reason: below judge pass bar (mean 1.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.96950534
lat: 47.31781049
eave_height_m: 9.4
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84001488.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84001488.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84001488
sculpt: sculpt.py
anchor:
  lon: -95.96950534
  lat: 47.31781049
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000012000000eec8fdb30bfe57c0226fb9fab1a84740e0675c3810fe57c099e7d209b2a84740bc04a73e10fe57c0362ed27aaea84740039a63d410fe57c05fad7f7caea8474021f829d810fe57c07e141a2daca84740b0fac85210fe57c055956c2baca84740c237a85810fe57c0a46c36fba8a847402a5778970bfe57c0983446eba8a84740181a99910bfe57c0ae98b624aca847404eee77280afe57c0311bae1faca84740ad0dba290afe57c0d2fe0758aba84740cd32d5dd06fe57c04344204daba84740d337c4d306fe57c0e7429bd2b0a847402513a6de09fe57c0e13dacdcb0a847408432e8df09fe57c02f51bd35b0a8474030455e7b0bfe57c0accec53ab0a84740dc4603780bfe57c08dafe2f9b1a84740eec8fdb30bfe57c0226fb9fab1a84740
  bbox:
  - -95.9697781
  - 47.317655
  - -95.9691667
  - 47.3179333
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 1.9
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.0
  - 1.5
  - 2.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 1.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: mn2 sculptor tranche (2026-12-31 earlier run; agent id not recorded)
  judge_agent: 2e002fcd-8d9c-4aed-bac0-857bf55df454 (coordinator, did not sculpt;
    spawn unavailable)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84001488 — Mahnomen County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1909 two-story flat-roofed red-brick Neoclassical courthouse on high raised basement, limestone sills/watercourse, three bays on front and sides with slightly projecting center bays, front center pavilion with brick pilasters rising to classical pediment with partial returns enclosing 'Mahnomen Co. Courthouse', dentillated cornice, rectangular first-floor and arched second-floor windows (arched tops later metal-panelled), limestone entablature over entrance; 1977 large lower two-story brick addition behind (west) attached by brick-and-glass passageway, wide low windows, all rear original fenestration covered. Photos 1 and 3 viewed (front east elevation; side+addition).

## Match decision

Chosen candidate 0: score 35.8, dist 4.2 m, area 1064.5 m2, height 7.66 m, sources OpenStreetMap+Microsoft ML. Merged footprint contains original east block (15.3x18.7 m), connector and 1977 west addition; all three masses modelled within footprint. Identity confident (courthouse block, Main St east front); footprintProblem merged/complex in spirit - original+addition in one GERS.
Anchor = footprint ring vertex-mean (-95.96950534, 47.31781049), never the NRHP point [-95.96929037999996, 47.31769110100004].

## Model / stages / palette / heights

1. Massing: footprint-rooted masses at frame angle 0 deg per nomination/photos.
2. Openings/features: documented bay rhythm, doors and windows.
3. Refinement: cornices/bands, pediments/porch/chimneys/signage slabs as documented; lettering not modelled.

Heights eave 9.4 m / total 10.6 m from documented dimensions and photo proportion.
Palette WALL [0.55, 0.3, 0.22, 1], ROOF [0.35, 0.33, 0.31, 1], ACCENT [0.16, 0.18, 0.2, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — nomination text/photos (or MN SHPO nomination for Teien) were sufficient.

## Judge reviews

# Judge review — mahnomen 84001488

Judge: coordinator agent 2e002fcd-8d9c-4aed-bac0-857bf55df454 (did not sculpt this building; sculptor was an earlier mn-tranche agent, id not recorded). Independent of sculptor; subagent spawn was unavailable this run, so one coordinator judged all 38 — labelled honestly, not six separate judges.
Evidence: nomination text/photos in cache (or text-only/not-digitized as noted in README), building README match decision, render of candidate.gltf compared with photo/text.

Scores: 2/2/1.5/2/2 = 1.90
Verdict: HELD
Largest discrepancy: historic 2-story block flattened into slabs; merged original+1977 addition footprint
footprintProblem: too-big

Critique: Arched windows only on small block; pediment/signage absent, brick beige. Detail: parapet/cornice missing.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar models remain held and iteration continues in later rounds (fix + separate re-judge owed, spawn unavailable this run).
