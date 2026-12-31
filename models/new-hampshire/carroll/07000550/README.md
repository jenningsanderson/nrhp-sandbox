---
nrhp_ref: '07000550'
name: Wakefield Town Hall and Opera House
state: new-hampshire
county: carroll
city: Wakefield
address: 2 High St.
gers_id: 72144f9d-4e71-4899-8659-deb790809e0c
overture_version: 2
status: finished
held_reason: null
lon: -71.0301108125
lat: 43.554095525
eave_height_m: 10.5
total_height_m: 22.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000550.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000550.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000550
sculpt: sculpt.py
anchor:
  lon: -71.0301108125
  lat: 43.554095525
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000a08614a8eac151c0dc03beece8c64540296a1fe1eac151c033993b44edc6454040ee6cd9ebc151c099a66329edc64540ab5ca8fcebc151c09710bdd6efc64540c14debdbeec151c05cf80b87efc64540eb9e86b9eec151c05184d4edecc64540cdde63faefc151c07bd56fcbecc64540e5db16c0efc151c0304ad05fe8c64540a08614a8eac151c0dc03beece8c64540
  bbox:
  - -71.0302721
  - 43.5539665
  - -71.0299473
  - 43.5541943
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
  sculptor_agent: 12766158-ec8c-48ff-82f5-e11f3783d6e5
  judge_agent: a16e8c90-dc57-4241-82c7-734f8dfd55db
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07000550 — Wakefield Town Hall and Opera House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

1895 brick Romanesque town hall/opera house, 46x78ft 2-story hip-roof block on above-grade basement, faces west, 75ft square pyramid-roofed stair/bell/clock tower projecting slightly at SW corner with wall gables, belfry openings + clock faces + finial, large gabled dormers centered N/W/S with louvered lunettes, brick chimneys by S and N dormers, deep gable entry porch on granite Corinthian columns over recessed center entries under semicircular arch, large semicircular-arch tripartite window left of entry, triple window above porch, round-headed 2nd-story windows, segmental basement windows, belt/string courses, paired eave brackets. 1999 connector north (in footprint north protrusion) modelled low. Photos 1/3 viewed.

## Match decision

confident: 72144f9d-4e71-4899-8659-deb790809e0c v2 score 107.6 dist 0.0m area 498.3m2 name=Wakefield Town Hall evidence=['point-in-footprint', 'dist 0.0m', "name-sim 0.70 'Wakefield Town Hall'"]. Overture release 2026-12-16.0.
Anchor = primary footprint ring vertex-mean (-71.0301108125, 43.554095525), never the NRHP point [-71.03001540599996, 43.55406286700003].


## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs/towers per nomination (u at 0°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or flagged inference).
3. Refinement: bands/cornices, porches/porticoes, chimneys, dormers, signs (lettering not modelled), steps/rails as documented.

Heights eave 10.5 m / total 22.9 m. Eave 10.5m; total 22.9m = documented 75ft tower; main ridge 13.6m.
Mapillary: not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 07000550 Wakefield Town Hall and Opera House
Judge agent: a16e8c90-dc57-4241-82c7-734f8dfd55db (separate judge)
Final scores: 4/4/4/4/4 = 4.00
Verdict: PASS
Largest discrepancy: Deepen entry porch and add wall gables/belfry detail to tower
footprintProblem: none
Brick hip block, SW pyramid tower at documented 75ft, dormers N/W/S, arched openings and clock discs match nomination/photos.
Entry porch is shallow with only two columns vs deep granite-column porch; tower wall gables are absent.
Belt courses, brackets, chimneys and 1999 north connector low massing are present; footprint/name identity confident.
