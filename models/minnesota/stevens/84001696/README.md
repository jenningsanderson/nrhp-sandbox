---
nrhp_ref: '84001696'
name: Morris Industrial School for Indians Dormitory
state: minnesota
county: stevens
city: Morris
address: Off 4th St.
gers_id: 98dbf47a-feda-410f-8d2c-38a08c524cd2
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.90130303
lat: 45.58909817
eave_height_m: 8.2
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84001696.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84001696.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84001696
sculpt: sculpt.py
anchor:
  lon: -95.90130303
  lat: 45.58909817
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000836c59beaef957c0ac7c85bb69cb464070e18ad5b0f957c01dc29db069cb4640ac860ecbb0f957c079ebfcdb65cb4640b7a7f5c8b0f957c03d49152065cb4640b4cbb73eacf957c01afd683865cb4640a2a5e14aacf957c0fa75f1c869cb4640836c59beaef957c0ac7c85bb69cb4640
  bbox:
  - -95.9014181
  - 45.5890236
  - -95.901138
  - 45.5891658
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.0
  - 2.0
  - 2.0
  - 4.5
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 26c8012e-e4eb-497a-8d5a-a3e614d3facf
  judge_agent: efd0872e-b2c2-45c7-b1a2-73b29234e4f9
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84001696 — Morris Industrial School for Indians Dormitory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1899 Morris Industrial School for Indians Dormitory, 2.5-story rectangular red brick on rusticated stone foundation, hipped roof, regularly spaced single double-hung 6/6 windows with stone sills and segmental-arched lintels first and second stories, two projecting wall chimneys rear removed above roofline, open portico at front central entrance not original (West Central School era), south edge of central mall, now Multiethnic Resource Center.

## Match decision

Chosen GERS `98dbf47a-feda-410f-8d2c-38a08c524cd2` v2, score 90.0, dist 0.0 m,
area 335.0 m², sources OpenStreetMap, Microsoft ML Buildings.
score 90.0 point-in-footprint, dist 0.0m, area 335.0m2, margin 72.8, name Multiethnic Resource Center matches documented current use. Identity confident.
Anchor = footprint ring vertex-mean (-95.90130303, 45.58909817), never the NRHP point
(-95.90129465099994, 45.58913628300007).

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit sub-masses on footprint axes
   (u at 0.9°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 8.2 m / total 11.6 m from nomination form,
documented dimensions where given, and photo proportion (see sculpt.py SPEC note).
Gaps/inference are flagged in held_reason and match decision above; unseen
elevations follow the documented rhythm. Mapillary not used — NPS text/photos
were sufficient.

## Judge reviews

# Judge review — stevens 84001696 Morris Industrial School for Indians Dormitory

Judge: independent judge agent efd0872e-b2c2-45c7-b1a2-73b29234e4f9 (did not sculpt this building; sculptor agent id not recorded in README/agents_by_ref.json).
Evidence: nomination Section 7 text and Photos PDF sheet in cache-mn9, building README match decision, render of candidate.gltf (pipeline/render_gltf_png.py) compared with photo/text. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each).

Scores: 3.5/2/2/2/4.5 = 2.80
Verdict: HELD
Largest discrepancy: regularly spaced 6/6 fenestration on both stories and front central portico are missing; only sparse arched windows read
footprintProblem: none

Critique: Massing/roof: 2.5-story rectangular block with hipped roof and stone foundation band matches the nomination outline. Openings/bays: windows are far sparser than the documented regular single double-hung rhythm and read as pointed arches rather than segmental-arched 6/6 sashes with stone sills. Features: one projecting wall chimney reads, second rear chimney and front open portico are absent; small roof dormer/cupola-like form is not the documented silhouette. Materials/color: red brick on rusticated stone renders beige with a pale base. Footprint: point-in-footprint, score 90.0, name matches documented current use; identity confident.
Regression/detail: window regularity fails by omission; no spire/statue/signage; chimneys should be two rear wall chimneys removed above roofline, dormer not documented as modelled.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar model remains held and a fix round addressing the largest discrepancy plus separate re-judge is owed. No sculpt.py edits made by judge.
