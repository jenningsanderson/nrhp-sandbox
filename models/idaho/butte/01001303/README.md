---
nrhp_ref: '01001303'
name: Arco Baptist Community Church
state: idaho
county: butte
city: Arco
address: 402 W. Grand Ave.
gers_id: 957590a5-c1da-4435-b015-57b07efa2d5a
overture_version: 2
status: finished
held_reason: null
lon: -113.3046603
lat: 43.634031263
eave_height_m: 7.0
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01001303.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01001303.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01001303
sculpt: sculpt.py
anchor:
  lon: -113.3046603
  lat: 43.634031263
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000007f445db57c535cc074d190f128d14540fbbb2d477e535cc0cc3e34982bd1454024bfd94180535cc0eb77bc2429d145400575801681535cc0c1c4c48b2ad14540229c604983535cc00921d6d127d1454029f2da5b80535cc0241928df22d14540f54311f77d535cc0e11d2ad725d1454090c01f7e7e535cc004ac55bb26d145407f445db57c535cc074d190f128d14540
  bbox:
  - -113.3048881
  - 43.6338767
  - -113.3044866
  - 43.6341429
publishable: true
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: none
---

# 01001303 — Arco Baptist Community Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-5 fix).
Status held: awaiting independent judge; L footprint tower/sanctuary division inferred from photo+nomination. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos viewed where digitized)

88x70ft L-shaped two-story lava-rock Romanesque church, concrete basement, deep-set 12/12+8/8 sash concrete sills/lintels, metal gabled roof enclosed eaves, central tower paired louver openings concrete string/pediment coursing wood cross added 1999, main entrance Grand Ave three-lite double door concrete arch keystone opaque arched window stoop cheek walls, triple stained-glass banks sanctuary sides, triple vertical stained glass NE end center raised. Photo 1 viewed front to northwest.

## Match decision

Corrected rematch score112.6 point-in-footprint name-sim0.91 'Baptist Community Church' area468.8m2 L footprint; ML fragment east rejected. Original matcher scored named footprint 111m away (bug).
Chosen GERS `957590a5-c1da-4435-b015-57b07efa2d5a` v2, corrected score 112.6, dist 0.0 m,
area 468.8 m², sources OpenStreetMap, Microsoft ML Buildings, Overture 2026-12-16.0.
Matcher-bug note: supplied `idaho-matches.json` distances/scores are wrong — its
`shapely.affinity.scale(..., origin=pt)` maps the NRHP point to itself, not (0,0),
so scoring was centred ~112 m east of each point and true footprints scored as
~112 m away. Candidates were re-matched correctly from the cached Overture
2026-12-16.0 footprints (`cache-tranche1-2/rematch.json`); east-shifted original
candidates were rejected with that evidence.
Anchor = footprint ring vertex-mean (-113.304660300, 43.634031263), never the NRHP point
(-113.30470901099994, 43.63393267300006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 27.2×22.1 m frame at 40°, roof/tower
   massing per nomination (see sculpt.py stage-1 block in rounds).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 7.0 m / total 10.5 m from nomination form, stories and
photo proportion (Overture height 5.220472812652588). Palette/texture `stone` per
nomination materials. Gaps/inference are flagged in held_reason and match decision
above; unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient or, where not digitized, the detailed Section 7 text was used.

## Stage 5 fix (2026-12-30)
Sanctuary and tower roofs gabled (not pyramidal caps), stone gable ends; wood cross crowning tower ridge; paired louver tower openings with slats; concrete string/pediment coursing; NE triple vertical glass with centre raised.
Regression check: window regularity/bay rhythm and silhouette (roof form, spire/cross, dormers, chimneys) re-checked against nomination text/photos; no over-complication added. Held verdict and identity/footprint caps above remain honest — awaiting independent re-judge, no pass claimed. `candidate.gltf` = `rounds/stage-5.gltf`, built by clean `sculpt.py` (no arguments).

## Judge reviews

# Judge review — 01001303 Arco Baptist Community Church

Independent critical judge (did not sculpt this model). Rendered candidate.gltf
(single isometric + four-azimuth views) and compared against nomination
Section 7 text and digitized photos in the tranche1-2 evidence cache;
rematch.json true distances/areas used for footprint fit. Regression/detail
pass: identity, window regularity/bay rhythm, and silhouette details
(spires/crosses, chimneys, dormers, signage) checked against NPS evidence.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/4/3/4/3 = 3.4
Verdict: HELD
Largest discrepancy: Sanctuary/tower roofs read hipped/pyramidal caps instead of the photo's gabled metal roof; tower cross sits on the tower face, not crowning it
footprintProblem: none

Point-in-footprint, name-sim 0.91, dist 0.0 m, L footprint 468.8 m2 vs 88x70 ft envelope, identity certain. Lava-rock stone texture, arched entrance with stoop, triple stained-glass banks and NE triple vertical glass are strong; paired louver tower openings and concrete string/pediment coursing weak.

## Independent re-judge — stage-5 (2026-12-30)
Rendered candidate.gltf (= rounds/stage-5.gltf) in four azimuths and compared against Section 7 text and digitized photos in cache-tranche1-2; regression/detail pass on identity, window regularity/bay rhythm, and silhouette details. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3. Gabled sanctuary/tower roofs, cross crowning tower ridge, paired louver openings, string/pediment coursing and triple stained glass match photo; no silhouette regression.
Final scores: 3/4/4/4/3 = 3.6
Verdict: PASS
Largest discrepancy: Intersecting gabled roofs still read partly pyramidal in isometric and central tower is dormer-like against sanctuary mass
footprintProblem: none
