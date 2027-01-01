---
nrhp_ref: '82002944'
name: Carlson, Ole, House
state: minnesota
county: dodge
city: Kasson
address: Hwy. 15
gers_id: 8bd21f7d-b7fe-4f1a-87e5-ea08b303bef5
overture_version: 4
status: finished
held_reason: null
lon: -92.697849
lat: 43.9542225
eave_height_m: 7.0
total_height_m: 9.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002944.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002944.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002944
sculpt: sculpt.py
anchor:
  lon: -92.697849
  lat: 43.9542225
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000438cd7bcaa2c57c0ed832c0b26fa4540438cd7bcaa2c57c08f17d2e121fa4540aab9dc60a82c57c08f17d2e121fa4540aab9dc60a82c57c0ed832c0b26fa4540438cd7bcaa2c57c0ed832c0b26fa4540
  bbox:
  - -92.697921
  - 43.954159
  - -92.697777
  - 43.954286
publishable: true
footprint_problem: one-of-several
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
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
---

# 82002944 — Carlson, Ole, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1880 large two-story almost-square brick farmhouse, symmetrical, hip roof with roof deck (balustrade missing), projecting central gabled pavilion, small one-story brick summer-kitchen addition west/rear, Italianate 2-over-2 sash in tall openings with keystone segmental-arch hoods, hooded double front entrance; photos show four-bay side elevation, stone foundation, two chimneys, bracketed eaves.

## Match decision

Chosen GERS `8bd21f7d-b7fe-4f1a-87e5-ea08b303bef5` v4, score 37.8, dist 2.2 m,
area 163.0 m², margin 37.8 over next candidate, sources ['Microsoft ML Buildings'],
evidence ['dist 2.2m']. Anchor = footprint ring vertex-mean
(-92.69784900, 43.95422250), never the NRHP point (-92.69783411499998, 43.95430546800003).
Identity confidence / flags: awaiting judge; rear addition outside footprint not modelled.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/dormers/signage band as documented; lettering not modelled.

Heights eave 7.0 m / total 9.3 m from nomination form and photo
proportion. Palette wall [0.56, 0.31, 0.23, 1], roof [0.48, 0.46, 0.44, 1], accent/trim [0.84, 0.78, 0.64, 1],
texture brick. Gaps/inference flagged in held_reason and Evidence;
unseen elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 82002944

Scores: 4/4/3/4/3 = 3.6
Verdict: PASS
Largest discrepancy: small one-story summer-kitchen addition is omitted and central gabled pavilion is under-scaled
footprintProblem: one-of-several

Section 7/photos: 1880 large two-story almost-square brick farmhouse, symmetrical, hip roof with roof deck, projecting central gabled pavilion, small one-story brick summer-kitchen west/rear, Italianate 2-over-2 tall sash with keystone segmental-arch hoods, hooded double entrance, stone foundation, two chimneys. Model captures square brick massing, hip roof/deck slab, pavilion, hooded entry/steps, four-bay side arched windows, foundation band and two chimneys. Detail error: brackets added although nomination explicitly says eave brackets were never applied—remove in fix round. Match 37.8/2.2m; footprint excludes summer kitchen. Regression/detail: window regularity/bay rhythm good, chimneys correct, bracket detail is invented.

Judge: independent mn19j, cache-mn19 evidence + candidate.gltf render (pipeline/render_gltf_png.py). Pass bar mean>=3.5, none<3, footprint>=3. No sculpt.py edits.
