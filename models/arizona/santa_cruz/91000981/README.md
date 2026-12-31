---
nrhp_ref: '91000981'
name: Canelo School
state: arizona
county: santa_cruz
city: Canelo
address: 18 mi. SE of Sonoita on AZ 93
gers_id: dea1475a-9d08-4706-8830-0d072cc19889
overture_version: 2
status: finished
held_reason: null
lon: -110.5106542
lat: 31.5420849
eave_height_m: 3.4
total_height_m: 5.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000981.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000981.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000981
sculpt: sculpt.py
anchor:
  lon: -110.5106542
  lat: 31.5420849
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007d981826aea05bc01629de12ca8a3f40d0d8f225afa05bc0934ac2cfc98a3f40d6afcff7aea05bc07f260c14c28a3f40836ff5f7ada05bc002052857c28a3f407d981826aea05bc01629de12ca8a3f40
  bbox:
  - -110.5106902
  - 31.5420239
  - -110.5106182
  - 31.5421459
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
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

# 91000981 — Canelo School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence
1912 Canelo one-room adobe school 42x22ft, 1 story rectangular, low-pitched front-gable tin roof (1934 over cedar), plastered adobe, bell tower 4x4ft pyramidal roof front, east 4 windows+door, west 5 windows, north front door, south blank; photo bell tower + tin gable. Openings follow text counts (east/west assignment to modelled sides inferred). Nomination Text + Photos PDFs fetched to cache-az2-1, Section 7/form read, photos viewed (rendered pages). Mapillary not used — NPS evidence sufficient / identity from match.

## Match decision
Chosen GERS `dea1475a-9d08-4706-8830-0d072cc19889` v2, score 55.6, dist 4.8 m, area 75.9 m², margin 55.6, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 4.8m', "name-sim 0.81 'Canille School'"]. Anchor = footprint ring vertex-mean (-110.51065420, 31.54208490), never NRHP point [-110.51066763999995, 31.542186800000025]. Held/identity: awaiting judge; name Canille School score55.6 dist4.8m.

## Model / stages / palette / heights
1. Massing: modelled block 6.2×12.8 m on footprint axes (u 4.6°, front +v, centre offset 0,0), roof per evidence.
2. Openings/features: explicit bay rhythm on modelled walls F/Bk/Lf/Rt (not footprint bbox).
3. Refinement: parapet/cornice/porch/tower/chimney/signage panel as documented; lettering not modelled.
Heights eave 3.4 m / total 5.0 m from form/photo proportion (inference where form silent). Palette wall [0.88, 0.82, 0.72, 1] roof [0.62, 0.6, 0.58, 1] accent [0.32, 0.28, 0.24, 1], texture adobe. Unseen elevations follow documented rhythm — flagged inference.

## Judge reviews

# Judge — 91000981 (independent, az2-1 Santa Cruz)

Scores: 4/4/4/4/4 = 4.00
Verdict: PASS
Largest discrepancy: bell tower belfry is simplified and its pyramidal cap sits high relative to the low-pitched tin gable
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).

Evidence: nomination Text Section 7/form and Photos from cache-az2-1 compared with a render of candidate.gltf (pipeline/render_gltf_png.py) and the sculpt.py opening/feature specification for elevations not facing the render camera.

Critique: One-room adobe school with front-gable tin roof, front door, documented side window counts (five one side, four plus door the other) and pyramidal-capped bell tower matches text and photo; footprint area is close to documented 42x22 ft and name match supports identity.

Regression/detail check: Bell tower is open-posted with pyramidal cap, not a solid spire; south blank wall respected in kind; no invented chimney.
