---
nrhp_ref: '86001133'
name: Johnson Home
state: oklahoma
county: carter
city: Ardmore
address: 400 Country Club Rd.
gers_id: de5be771-1aa3-4d6c-a3b2-2cc5c8eb739b
overture_version: 4
status: finished
held_reason: null
lon: -97.13487573
lat: 34.21504519
eave_height_m: 4.2
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001133.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001133.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001133
sculpt: sculpt.py
anchor:
  lon: -97.13487573
  lat: 34.21504519
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000f56cb136a14858c0bd91d49d821b4140a876e162a04858c0ed0104bd811b414002df23519e4858c0859a7c0e871b41403d505daf9f4858c0a8e0f082881b4140967e1d93a04858c0d9846a39861b4140d120054fa14858c038a11001871b4140c0a1a64ca04858c0ae557199891b41408acdc7b5a14858c0f415a4198b1b4140e2e47e87a24858c01fe340fe881b41400c337e2ba34858c00d8cbcac891b414065332ceba34858c032827cbf871b4140d0d2156ca34858c097056e38871b414041b96ddfa34858c05cd94f10861b414029bf5653a34858c0dfa3fe7a851b41409a8ea5b4a34858c09ea00381841b41402a52616ca14858c0cf166b13821b4140f56cb136a14858c0bd91d49d821b4140
  bbox:
  - -97.1350048
  - 34.2148968
  - -97.1346629
  - 34.2151825
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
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

# 86001133 — Johnson Home

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

Johnson Home: one-story U-shaped coursed ashlar granite, multi-level Spanish red-tile low cross-hipped roof, arched doors/windows, entry pavilion French doors fanlight, arcaded porches/patios granite columns, balustraded front porch granite staircase/urn cornerstones, porte-cochere wing. Photos viewed.

## Match decision

Chosen GERS `de5be771-1aa3-4d6c-a3b2-2cc5c8eb739b` v4, score 90.0, dist 0.0 m,
area 533.1 m², sources Microsoft ML Buildings. Score 90.0 point-in-footprint margin 89.4, 533m2 incl U courtyard/porches. Identity confidence high.
Anchor = footprint ring vertex-mean (-97.13487573, 34.21504519), never the NRHP point
(-97.13484686599998, 34.21497231300003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 24.8×27.7 m frame on footprint axes (u at 57.1°),
   roof/tower massing per nomination (hip).
2. Openings/features: 6-bay front / 5-bay sides, 1 floor(s),
   arch openings, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage
   as documented in sculpt.py; lettering not modelled.

Heights eave 4.2 m / total 6.2 m from nomination form, story count and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient or not digitized as noted.

## Judge reviews

# Judge — 86001133 Johnson Home
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-5 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: documented porch, arcade absent/weak in sculpt.py
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Johnson Home: one-story U-shaped coursed ashlar granite, multi-level Spanish red-tile low cross-hipped roof, arched doors/windows, entry pavilion French doors fanlight, arcaded porches/patios granite columns, balustraded front porch granite staircase/urn cornerstones, porte-cochere wing. Photos viewed. Model: 1. Massing: footprint-rooted 24.8×27.7 m frame on footprint axes (u at 57.1°), roof/tower massing per nomination (hip). 2. Openings/features: 6-bay front / 5-bay sides, 1 floor(s), arch openings, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage as docu Match: score 90.0, dist 0.0 m, area 533.1 m², sources Microsoft ML Buildings. Score 90.0 point-in-footprint margin 89.4, 533m2 incl U courtyard/porches. Identity confidence high. Anchor = footprint ring vertex-mean (-97.13487573, 34.21504519), never the NRHP point (-97.13484686599998, 34.21497231300003). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 win calls, 3 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
