---
nrhp_ref: '84000002'
name: Williams, Dr. Robert George, House
state: arkansas
county: ashley
city: Parkdale
address: AR 8 and 209
gers_id: 84ddfb96-5e78-47d8-b4cd-a87377eeb256
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity held: assumptive/merged match, see README match decision'
lon: -91.54881396
lat: 33.12153374
eave_height_m: 7.0
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000002.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000002.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000002
sculpt: sculpt.py
anchor:
  lon: -91.54881396
  lat: 33.12153374
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009cdf30d120e356c05d589297908f4040192f27b220e356c0186250018b8f4040b5ceae311ee356c0d7cee6278b8f4040387fb8501ee356c01bc528be908f40409cdf30d120e356c05d589297908f4040
  bbox:
  - -91.548878
  - 33.1214296
  - -91.5487179
  - 33.1216047
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity held: assumptive/merged match, see README
    match decision'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000002 — Williams, Dr. Robert George, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photo plates in Text PDF viewed; separate Photos PDF is a not-digitized placeholder)

1903, remodelled 1917 Colonial Revival, 2.5-story frame, novelty siding, brick piers, gabled side/rear additions, two-story flat-roof three-sided portico south with seven fluted Doric columns extending to east porte-cochere, second-floor sawn-slat railing, sidelight/transom entry, large 1/1 front windows, triple second-floor window, pair fixed gable windows, west shed porch + stair windows, rear two-story water tower low pyramid roof + sleeping porches. Front photo viewed: white, tall columns, balcony rail, front gable. Photos PDF placeholder; plates in Text viewed.

## Match decision

Chosen GERS `84ddfb96-5e78-47d8-b4cd-a87377eeb256` v4, score 27.2, dist 12.8 m,
area 268.7 m², sources Microsoft ML Buildings. score 27.2, dist 12.8m, area 268.7m2, margin 27.2; nearest <=25m at AR 8/209 corner, 14.9x19.4m fits house+portico; assumptive identity_held=true.
Anchor = footprint ring vertex-mean (-91.54881396, 33.12153374), never the NRHP point [-91.54900742499996, 33.121425206000026].

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s), roof form per nomination (see sculpt.py `massing`).
2. Openings/features: bay rhythm, doors/windows, porch/tower/chimneys per Section 7/photos (`openings`).
3. Refinement: rails, dormers, bands, steps, documented silhouette details (`refine`).

Heights eave 7.0 m / total 10.6 m from story count and photo proportion.
Palette WALL [0.9, 0.88, 0.8, 1] ROOF [0.32, 0.3, 0.28, 1] ACCENT [0.18, 0.22, 0.24, 1] texture wood, from documented materials (B/W photos; colour inferred where nomination silent, flagged).
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photo plates were sufficient for form; no signage lettering modelled.

## Judge reviews

# Judge — 84000002 (Ashley County, Arkansas)

Independent judge (ar-ashley-judge), separate from sculptor. Compared candidate.gltf render and sculpt.py/README against nomination Section 7 and photo plates in cache-ashley-a/cache-ashley-b (not-digitized cases noted). Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3. Wall texture is not shown by the flat render script, so materials judged from palette/texture in sculpt.py.

Scores: 4/3/4/3/3 = 3.40
Verdict: HELD
Largest discrepancy: rear two-storey water tower with low pyramid roof and sleeping porches are present in code but barely legible, and front large/triple windows are hidden behind the portico
footprintProblem: none

2.5-storey frame house, two-storey three-sided portico with seven Doric columns to east porte-cochere, balcony rail, side/rear gabled additions and white palette match nomination/photo. Identity assumptive nearest; footprint fits house+portico. Regression/detail: regular column/bay rhythm, gable pair windows present, no dormer/signage; water-tower silhouette should be strengthened, not simplified away.
