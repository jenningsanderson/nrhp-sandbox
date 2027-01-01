---
nrhp_ref: '88002083'
name: District No. 132 School
state: minnesota
county: beltrami
city: Pinewood
address: CR 500
gers_id: e982ff52-bbf2-410f-8c70-db38c477b6e2
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.12867246
lat: 47.73092657
eave_height_m: 7.2
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88002083.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88002083.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88002083
sculpt: sculpt.py
anchor:
  lon: -95.12867246
  lat: 47.73092657
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000003b8f8aff3bc857c0ebde2f0b92dd47407be871ce3ec857c06257491a92dd47400fbf51e13ec857c0dce742f68bdd4740d56a59083cc857c03bf07be58bdd4740b80c93043cc857c0e18ad5308ddd47408fc4cbd339c857c0295140248ddd47406b4a0dc839c857c0e63b9dd090dd474058ed50033cc857c09e7532dd90dd47403b8f8aff3bc857c0ebde2f0b92dd4740
  bbox:
  - -95.1288379
  - 47.7308318
  - -95.1285267
  - 47.7310212
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88002083 — District No. 132 School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Debs Consolidated School c.1915: rectangular wood-frame two-story hip-roofed school, concrete foundation, clapboard/corner boards, composition shingles, white paint; principal west facade Classical Revival with frieze, monumental paired porticos with oculus in tympanum, panelled pilasters, twin Tuscan columns in antis on stepped podium sheltering door + tall 55-light window, three-bay center with false balcony, end bays, square bell tower on flared base with pyramidal roof/flagpole; south gallery addition, east window banks + garage addition. Photo confirms.

## Match decision

Chosen GERS `e982ff52-bbf2-410f-8c70-db38c477b6e2` v1, score 30.1, dist 9.9 m,
area 396.1 m², margin 23.9 over next candidate, sources ['OpenStreetMap'],
evidence ['dist 9.9m']. Anchor = footprint ring vertex-mean
(-95.12867246, 47.73092657), never the NRHP point (-95.12849393199997, 47.73106790300005).
Identity confidence / flags: identity_held assumptive nearest (score<34, dist 9.9m); awaiting judge.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/dormers/signage band as documented; lettering not modelled.

Heights eave 7.2 m / total 10.0 m from nomination form and photo
proportion. Palette wall [0.92, 0.9, 0.84, 1], roof [0.38, 0.38, 0.4, 1], accent/trim [0.3, 0.32, 0.34, 1],
texture clapboard. Gaps/inference flagged in held_reason and Evidence;
unseen elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 88002083

Scores: 2/3/3/4/2 = 2.8
Verdict: HELD
Largest discrepancy: single rectangular hip-roof school is modelled as two large hip-roof blocks, treating gallery/garage additions as a second near-full-height building
footprintProblem: wrong-shape

Section 7/photos: rectangular two-story wood-frame hip-roof school, white clapboard, west Classical Revival facade with paired monumental porticos/oculi/pilasters/Tuscan columns, three-bay center/false balcony, square bell tower on flared base with pyramidal roof/flagpole, south gallery and east garage additions. Model codes porticos, oculus discs, balcony rail, bell tower/flagpole and white clapboard, but plan splits into west 13x21m block plus east 10x13m hip block plus garage, contradicting rectangular main massing in photo. Identity assumptive score 30.1/dist 9.9m. Footprint stepped shape likely merges additions. Regression/detail: bell tower silhouette correct (tower+pyramid+pole, not spire), portico columns present, windows regular but too many invented side/rear banks at full height.

Judge: independent mn19j, cache-mn19 evidence + candidate.gltf render (pipeline/render_gltf_png.py). Pass bar mean>=3.5, none<3, footprint>=3. No sculpt.py edits.
