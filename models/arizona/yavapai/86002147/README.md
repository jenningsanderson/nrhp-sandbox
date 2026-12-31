---
nrhp_ref: '86002147'
name: Building at 826 North Main Street
state: arizona
county: yavapai
city: Cottonwood
address: 826 N. Main St.
gers_id: 80154800-14a8-47f5-ab4a-8a6017938c66
overture_version: 2
status: finished
held_reason: null
lon: -112.02754552
lat: 34.74596086
eave_height_m: 4.6
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002147.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002147.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002147
sculpt: sculpt.py
anchor:
  lon: -112.02754552
  lat: 34.74596086
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009dfa9babc1015cc0311ddf837c5f4140ee2e06c5c5015cc0e42373767c5f4140659016c2c5015cc02733de567a5f4140debb17a9c1015cc009ec20657a5f41409dfa9babc1015cc0311ddf837c5f4140
  bbox:
  - -112.0276959
  - 34.745921
  - -112.0274451
  - 34.7459874
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.0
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

# 86002147 — Building at 826 North Main Street

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate.

## Evidence (Section 7 read; Photos PDF viewed)

1925 cast-block commercial building, 1 story 75x25ft, flat roof parapet, fixed plate glass + transom plate glass, recessed central double 9-light doors, plate-glass display windows, only cast-block commercial building in Cottonwood. Photo viewed. NPS Text+Photos PDFs cached in tranche cache-az5-2; Mapillary not used.

## Match decision

Chosen GERS `80154800-14a8-47f5-ab4a-8a6017938c66` v2, score 35.5, dist 4.5 m,
area 163.8 m², sources OpenStreetMap. score35.5 dist4.5m; near-tie 2d708e8a 264m2 rejected, dims match chosen 163.8m2.
Identity: identity confident by dims: 75x25ft form vs 22.9x7.2m footprint; front side inferred south.
Anchor = footprint ring vertex-mean (-112.02754552, 34.74596086), never the NRHP point [-112.02751585899995, 34.746027566000066].

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit blocks on footprint axes (u at 0.4°),
   roof/porch/tower massing per nomination; cross-gables kept separate where documented.
2. Openings/features: bay rhythm, doors/windows on modelled walls (not bbox), porches attached.
3. Refinement: bands/cornices, rails, signage bands (lettering not modelled), chimneys/dormers only where documented/photographed.

Palette wall [0.72, 0.7, 0.66, 1] / roof [0.42, 0.4, 0.38, 1] / accent [0.24, 0.3, 0.32, 1], texture ashlar, from
documented materials (B&W photos; colour inferred from material, flagged).
Heights eave 4.6 m / total 5.2 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.

## Judge reviews

# Independent judge — 86002147 Building at 826 North Main Street

Scores: 4/3.5/3/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: plate-glass/transom storefront rhythm is simplified and side/rear windows are inferred
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5).
Pass bar: mean>=3.5, none<3, footprint>=3. Judge did not sculpt this building.
Evidence: nomination Section 7 text and Photos PDF from cache-az5-2, README match
decision, and stage-3 candidate render (candidate.gltf hash equals rounds/stage-3.gltf;
flat renderer ignores wall texture, so materials judged from palette/texture in sculpt.py/README).

Critique: One-storey flat-roof parapet cast-block commercial block, recessed central double doors, large display windows and transom band match form/photo; 22.9x7.2 m footprint matches 75x25 ft. Front side is inferred (south) and cast-block/ashlar texture is generic, but massing/openings are regular and legible.

Regression/detail check: Stage1->3 adds transom band/piers with regular storefront openings; no regression or invented signage/chimney.
