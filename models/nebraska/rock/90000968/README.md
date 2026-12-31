---
nrhp_ref: '90000968'
name: Rock County Courthouse
state: nebraska
county: rock
city: Bassett
address: State St. between Caroline and Bertha Sts.
gers_id: 9242492d-fc4c-4a15-ba94-c736e00a2de5
overture_version: 2
status: finished
held_reason: null
lon: -99.53611055
lat: 42.58264715
eave_height_m: 9.2
total_height_m: 9.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000968.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000968.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000968
sculpt: sculpt.py
anchor:
  lon: -99.53611055
  lat: 42.58264715
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000736726184ee258c0534f30ad974a4540c559113551e258c01893a3a5974a4540d17af83251e258c0b9066cbd954a4540ad5c5e6f51e258c0254795bc954a4540595e036c51e258c0328bf5b2924a4540123c743051e258c0c74accb3924a45401e5d5b2e51e258c09e4720b9904a4540fcee0c094ee258c04544d6bf904a4540f0cd250b4ee258c0083a5ad5924a454061e52bdc4de258c0083a5ad5924a4540ea831bdf4de258c0546f0d6c954a4540b428a2154ee258c0bfaf366b954a4540736726184ee258c0534f30ad974a4540
  bbox:
  - -99.5362204
  - 42.5825416
  - -99.5360022
  - 42.5827538
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 43eb630e-a45b-4171-8ae2-4ed56d41ab99
  judge_agent: 9aef2fda-54e7-4574-ad8b-9eb0b5d1b088
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90000968 — Rock County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Section 7 + Photos 1-2 viewed (S+W facades; W facade). Art Deco County Citadel, 78x53ft, two stories on raised basement, flat roof, white-painted concrete walls, prominent slightly projecting west entry pavilion with raised parapet, incised 'Rock County Court House' panel, three-part stair window with tall transoms, three geometric panels over wood double doors with multi-pane transom, single flanking windows, chevron-panel cornice, three bays of rectangular windows flanking pavilion, recessed panels between stories on all facades, paired-window repetition + raised parapet on other sides, steps to centered entrance. Separate 30x84ft stucco utility/storage building on site is the second contributing building (not this footprint; not modelled).

## Match decision

Chosen GERS `9242492d-fc4c-4a15-ba94-c736e00a2de5` v2, score 36.6, dist 28.4 m,
area 388.6 m², sources OpenStreetMap, Microsoft ML Buildings. Chosen named candidate score 36.6 dist 28.4m exact name 'Rock County Courthouse' area 388.6m2; nearest unnamed 257.6m2/h3.73m at 3.6m (score 36.4) explicitly REJECTED as the one-story utility/storage building, not the two-story courthouse. 23.5m west facade matches documented 78ft; depth 17.9m incl. pavilion vs 53ft. Identity confident by name+size convergence despite score margin only 0.2.
Anchor = footprint ring vertex-mean (-99.53611055, 42.58264715), never the NRHP point
(-99.53567280799996, 42.582786275000046).

## Model / stages / palette / heights

1. Massing: footprint-rooted 17.9×23.5 m frame (u at 0.0°),
   roof/massing per nomination and photos (see sculpt.py docstring).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, columns/porch/canopy/signage/chimneys/steps
   as documented; lettering not modelled.

Heights eave 9.2 m / total 9.9 m. Eave 9.2m/total 9.9m from raised-basement+two-story form + photo proportion; Overture height 6.76m not used as total.
Palette wall [0.9, 0.89, 0.85], roof [0.42, 0.43, 0.45], accent [0.2, 0.23, 0.27],
texture stucco, from evidence above. Gaps/inference are flagged in
held_reason, evidence and match decision; unseen elevations follow the
documented rhythm.

## Judge reviews

# Judge — 90000968 Rock County Courthouse (independent judge ne1-4, did not sculpt)

Scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Chevron cornice panels, geometric panels over the doors and recessed spandrel panels are reduced to plain trim bands, and the incised name panel carries no lettering.
footprintProblem: none

Evidence checked: nomination Section 7 text and Photos 1-2 in cache-ne1-4 (south+west facades; west facade), candidate render, sculpt.py/README.
Critique: Art Deco County Citadel reads correctly — two stories on raised basement, flat roof, white-painted concrete, slightly projecting west entry pavilion with raised parapet, tall three-part stair window, flanking single windows, three window bays each side of the pavilion, paired-window repetition on other facades, spandrel and cornice bands, entrance steps. The 23.5 m west facade matches the documented 78 ft, and rejecting the nearest unnamed footprint as the one-story 30x84 ft utility building in favour of the named courthouse footprint is well argued by name+size convergence. Deductions: ornament is band-level only, paired-window grouping is approximated by single windows, and eave 9.2 m sits well above the Overture height (6.76 m) on photo proportion alone. Window regularity is good with no overlapping complexity; silhouette check: raised pavilion parapet present, no invented spire/chimneys/dormers/signage. The separate utility building is correctly not modelled in this footprint.
