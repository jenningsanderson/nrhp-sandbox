---
nrhp_ref: '86002118'
name: Chicago, Milwaukee, St. Paul and Pacific Depot
state: minnesota
county: big_stone
city: Clinton
address: Main and Center Sts.
gers_id: 571a5479-d361-4fe3-945d-82e0689a1b04
overture_version: 2
status: held
held_reason: 'identity_held: 26.4/13.6m named footprint over nearer unnamed'
lon: -96.43721445
lat: 45.45971345
eave_height_m: 3.6
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002118.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002118.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002118
sculpt: sculpt.py
anchor:
  lon: -96.43721445
  lat: 45.45971345
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000015dff53efa1b58c0f26fe18ad5ba4640389b3347fb1b58c090df36aedaba4640432cac65fc1b58c013d8f73cdaba464020706e5dfb1b58c07568a219d5ba464015dff53efa1b58c0f26fe18ad5ba4640
  bbox:
  - -96.4372801
  - 45.4596283
  - -96.4371488
  - 45.4597986
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: 'identity_held: 26.4/13.6m named footprint over nearer unnamed'
  sculptor_agent: mn15 c5268b9c+b750de25
  judge_agent: mn15 judge 2544d0c3 (independent)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86002118 — Chicago, Milwaukee, St. Paul and Pacific Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

c.1885 small woodframe combination depot, one story gabled wood-shingle roof, clapboard, 6/6 sash, freight doors east+west, passenger door west, rectangular bay window west trackside (later enclosed), waiting room north/office middle/freight south, CLINTON sign in photo. Photos viewed. Nearest candidate rejected: named 'Clinton Depot' footprint chosen by name+long narrow plan convergence.

## Match decision

Chosen GERS `571a5479-d361-4fe3-945d-82e0689a1b04` v2, score 26.4, dist 13.6 m,
area 100.6 m², sources OpenStreetMap, evidence ['dist 13.6m'].
awaiting judge; identity_held: score 26.4/dist 13.6m, named footprint chosen over nearer unnamed. Anchor = footprint ring vertex-mean (-96.43721445, 45.45971345), never the NRHP point [-96.43742268999995, 45.459690032000026].

## Model / stages / palette / heights

1. Massing: footprint-frame bounds u -2.8..2.8, v -9..9 m at 15.6°, roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps, signs/crosses as documented; lettering not modelled.

Palette wall [0.62, 0.58, 0.5, 1], roof [0.32, 0.26, 0.2, 1], accent [0.25, 0.22, 0.2, 1], texture clapboard.
Heights eave 3.6 m / total 5.8 m. Eave 3.6m/total 5.8m from photo proportion, one-story depot.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 86002118 Chicago, Milwaukee, St. Paul and Pacific Depot

Independent critical judge (separate from sculptor, mn15 retry). Compared candidate render and sculpt.py against nomination Section 7 text and Photos PDF in cache-mn15 (11000469 Photos not digitized, text-only). Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each); pass bar mean >= 3.5, no category < 3, footprint fit >= 3. Wall colour is in the embedded wall texture, which the PNG renderer does not show.

Scores: 3.5/3.5/3.0/3.5/4.0 = 3.5
Verdict: PASS
Largest discrepancy: CLINTON sign is a blank trim panel and the enclosed rectangular bay window is simplified to a shed-roofed projection
footprintProblem: none

Massing/roof: long narrow one-story gabled combination depot (5.6x18.0 m) matches the photo and named footprint. Openings/bays: passenger/freight doors, 6/6-style sash rhythm and trackside bay are placed plausibly; east-side rhythm is inferred. Features: bay projection, chimney, eave band and sign panel present, lettering absent. Materials/color: clapboard texture with muted wall and dark wood-shingle roof plausible from the B&W photo. Footprint fit: named Clinton Depot footprint chosen over a nearer unnamed candidate, score 26.4/dist 13.6 m, 100.6 m2 versus about 101 m2 modelled plan.

Regression/detail check: stage-3 sign/chimney/band add no irregular openings; silhouette correctly has one small chimney and no dormers, signage panel is in the documented gable-side position.
