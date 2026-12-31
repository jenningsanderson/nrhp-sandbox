---
nrhp_ref: '100009873'
name: Deary Garage
state: idaho
county: latah
city: Deary
address: 307 Main Street
gers_id: f4811e85-5471-4975-a0c8-b85096f10661
overture_version: 1
status: finished
held_reason: null
lon: -116.56110274
lat: 46.79969646
eave_height_m: 5.0
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100009873.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100009873.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100009873
  shpo_form: https://history.idaho.gov/wp-content/uploads/ID_Latah-County_Deary-Garage_form.pdf
sculpt: sculpt.py
anchor:
  lon: -116.56110274
  lat: 46.79969646
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000f21f77b6ec235dc08264f0e65f66474093e92ba3ec235dc055ca21985966474006e5c7a9e7235dc008d1b58a596647403db9a640e6235dc0602aec585b664740efd64345e6235dc005e7e7e15f664740f21f77b6ec235dc08264f0e65f664740
  bbox:
  - -116.5613228
  - 46.7996076
  - -116.5609285
  - 46.7998017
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
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100009873 — Deary Garage

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate);
no stage-4 (judge gate scores stage 3).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; nomination photos viewed)

1926 one-story 7,500sqft commercial vernacular brick garage/gas station/Ford dealership, rectangular with slightly curved/angled SE entry facade at Main/2nd, flat roof low parapet metal coping, combed brick veneer, diamond brick panels above east storefronts and entry, dogtooth corner brickwork, overhead garage doors west/east elevations, large storefront windows south/east, paired sash on south. Photos 1-6: red brick, white-trim storefronts, rear west elevation plainer with sign.

## Match decision

Point-in-footprint score90, named Brush Creek Creamery (current use), 617m2 vs documented 697m2; outline with SE chamfer matches angled entry. NPS PDFs not digitized (placeholder PNG); nomination read from Idaho SHPO form PDF in cache. Chosen f4811e85-5471-4975-a0c8-b85096f10661 v1, score 90.0, dist 0.0 m,
area 617.2 m2. Anchor = footprint ring vertex-mean (-116.56110274, 46.79969646),
never the NRHP point (-116.56110999999999, 46.79972200000003).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 degrees).
2. Openings/features: documented bay rhythm, doors and windows (plain sash,
   dark glazing accent; arched/gothic only where documented).
3. Refinement: bands, chimneys, porch/balcony/steps, signs/cupolas as
   documented; lettering not modelled; wall colour set via
   write_model texture/wall_color (baseColorFactor).

Heights eave 5.0 m / total 5.9 m from nomination form, documented
dimensions and photo proportion. Wall [0.55, 0.24, 0.17, 1], roof [0.4, 0.38, 0.36, 1],
accent [0.10, 0.14, 0.18, 1], texture brick.
Gaps: heights and some bay positions from photo proportion where text is
silent; unseen faces kept plain/modest rather than invented grids.
Mapillary not used — NPS/SHPO text and photos were sufficient.

## Judge reviews

Scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Slightly curved/angled SE entry facade flattened to small chamfer; diamond brick panels pale/tiny and dogtooth corner brickwork absent
footprintProblem: none
