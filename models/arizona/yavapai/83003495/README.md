---
nrhp_ref: '83003495'
name: Hotel Vendome
state: arizona
county: yavapai
city: Prescott
address: 230 S. Cortez
gers_id: d5552316-3b8b-48d0-8a51-1d25b886251d
overture_version: 2
status: finished
held_reason: null
lon: -112.46913464
lat: 34.53880432
eave_height_m: 7.2
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003495.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003495.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003495
sculpt: sculpt.py
anchor:
  lon: -112.46913464
  lat: 34.53880432
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000040564b95031e5cc0815369d5f8444140d1b58a590a1e5cc0277e3100f9444140d7d182610a1e5cc0acb07499f54441407b12d89c031e5cc00586ac6ef544414040564b95031e5cc0815369d5f8444140
  bbox:
  - -112.4693836
  - 34.53874
  - -112.4689687
  - 34.5388489
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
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

# 83003495 — Hotel Vendome

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate.

## Evidence (Section 7 read; Photos PDF viewed)

1917 Colonial Revival 2-story brick hotel 36x123ft incl 2-story hipped veranda across east front, balustrades/box columns, triple-wythe red brick, stepped parapet, built-up roof, symmetrical coupled windows/central entries front+rear, 1/1 sash, corbelled brick cornice, applied Hotel Vendome sign over entry. Front photo viewed. NPS Text+Photos PDFs cached in tranche cache-az5-2; Mapillary not used.

## Match decision

Chosen GERS `d5552316-3b8b-48d0-8a51-1d25b886251d` v2, score 54.8, dist 10.2 m,
area 434.7 m², sources OpenStreetMap, Microsoft ML Buildings. point-in bce1a42d 147m2 rejected; named d5552316 score54.8, 37.9x11.5m matches 123x36ft.
Identity: identity confident by name+dims; point-in small footprint rejected.
Anchor = footprint ring vertex-mean (-112.46913464, 34.53880432), never the NRHP point [-112.46902004299994, 34.538936980000074].

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit blocks on footprint axes (u at -0.9°),
   roof/porch/tower massing per nomination; cross-gables kept separate where documented.
2. Openings/features: bay rhythm, doors/windows on modelled walls (not bbox), porches attached.
3. Refinement: bands/cornices, rails, signage bands (lettering not modelled), chimneys/dormers only where documented/photographed.

Palette wall [0.45, 0.22, 0.18, 1] / roof [0.3, 0.26, 0.24, 1] / accent [0.92, 0.9, 0.84, 1], texture brick, from
documented materials (B&W photos; colour inferred from material, flagged).
Heights eave 7.2 m / total 8.0 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.

## Judge reviews

# Independent judge — 83003495 Hotel Vendome

Scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: stepped parapet/corbelled cornice are weak and long side elevations use a generic coupled-window grid
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5).
Pass bar: mean>=3.5, none<3, footprint>=3. Judge did not sculpt this building.
Evidence: nomination Section 7 text and Photos PDF from cache-az5-2, README match
decision, and stage-3 candidate render (candidate.gltf hash equals rounds/stage-3.gltf;
flat renderer ignores wall texture, so materials judged from palette/texture in sculpt.py/README).

Critique: Two-storey brick mass 37.9x11.5 m matches 123x36 ft, two-storey hipped veranda across east front with columns/balustrade rails, central entries, sign band over entry (lettering not modelled) and regular 1/1-type openings match photo/text. Named footprint chosen over point-in fragment is well justified by dimensions.

Regression/detail check: Stage1->3 adds rails/band/sign band with regular windows; no regression. Silhouette: veranda hip correct, no invented chimney/dormer.
