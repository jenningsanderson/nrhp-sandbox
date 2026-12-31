---
nrhp_ref: '05001417'
name: Baker, W. C., House
state: oklahoma
county: jackson
city: Altus
address: 301 E. Commerce
gers_id: 8790293d-a464-4728-8a1a-0e49b93875a5
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held (small margin)
lon: -99.33076333
lat: 34.63922518
eave_height_m: 3.6
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001417.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001417.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001417
sculpt: sculpt.py
anchor:
  lon: -99.33076333
  lat: 34.63922518
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000eb5d17d929d558c0222290a6d551414013059f8b2bd558c0da5b25b3d5514140d243238e2bd558c04055e0bfd451414066a4390d2cd558c0281312c4d451414019c2d6112cd558c005717907d35141400152f6f12bd558c070b1a206d3514140ea0f28f62bd558c024be6e6cd1514140a20106932cd558c00c7ca070d1514140b43ee5982cd558c043531b41cf51414031d92e232bd558c049580a37cf514140fc389a232bd558c05b39c5f4ce51414002fc091d2ad558c01f7d38edce514140795d1a1a2ad558c084280417d051414062d630e829d558c05aa95615d0514140eb5d17d929d558c0222290a6d5514140
  bbox:
  - -99.330847
  - 34.6391274
  - -99.3306792
  - 34.6393341
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held (small margin)
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05001417 — Baker, W. C., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless flagged text-only)

c.1917 two-story stuccoed Airplane Bungalow Craftsman: low-pitched front gables surmounted by second-story monitor room with low gabled roof, wide overhangs, exposed rafters/beams, offset east gable, offset west porch 10x20ft with stucco piers+battered columns, ribbon/banded windows, 44 windows, grand front porch south. Photos viewed.

## Match decision

Chosen GERS `8790293d-a464-4728-8a1a-0e49b93875a5` v4, score 38.7, dist 1.3 m,
area 276.9 m², Overture height 2.595792531967163, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
score 38.7 dist 1.3m area 276.9 margin 5.8 over west neighbour - assumptive, identity_held; footprint includes porch/outbuilding spread. Anchor = footprint ring vertex-mean (-99.33076333, 34.63922518), never the NRHP point [-99.33085081999997, 34.63921489000006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.4×22.8 m block (u east, v north), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signs as documented; lettering not modelled.

5. Fix round (stage-5, addressing judge's largest discrepancy): regularised ribbon-window rhythm front/sides/monitor, battered porch piers with caps, monitor eaves band + brackets. Regression check vs stage-3: additions are documented features only, window regularity preserved, no new massing invented.

Heights eave 3.6 m / total 7.8 m from nomination/story count/photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos used, with text-only flags where Photos PDF was placeholder/not digitized.

## Judge reviews

# Judge — 05001417 Baker, W. C., House
Independent judge (separate from sculptor, Oklahoma wave3 B). Evidence: cache-ok3-5 nomination Section 7 + Photos PDF first photo where digitized (text-only/substitute flagged in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match record. Renderer painter-order diagonals not penalised.
Scores: 3/3/3/3/2.5 = 2.90
Verdict: HELD
Largest discrepancy: identity_held small margin; second-story monitor room/airplane-bungalow gables and 44 ribbon windows read messy/sparse, porch piers weak.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Low gables, wide overhangs, offset porch and stucco mass approximated; footprint includes porch spread. Scores reflect documented identity/footprint confidence as well as geometry; identity_held/merged/fragment matches cap footprint fit until rematch/verification.
Regression/detail check: chimney present; ribbon windows irregular in render, check regularity in fix; window/opening regularity checked in render, no complexity without evidence noted beyond gaps above.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 3/3.5/3/3/2.5 = 3.00
Verdict: HELD
Largest discrepancy: identity_held small margin unchanged; ribbon rhythm/monitor/porch piers regularised.
footprintProblem: none
