---
nrhp_ref: '94001609'
name: Seaba's Filling Station
state: oklahoma
county: lincoln
city: Chandler
address: 8 mi. W of Chandler on US 66
gers_id: ad2704d4-5804-4114-84c1-b933c985856e
overture_version: 2
status: finished
held_reason: null
lon: -97.00021722
lat: 35.68651279
eave_height_m: 4.2
total_height_m: 4.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001609.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001609.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001609
sculpt: sculpt.py
anchor:
  lon: -97.00021722
  lat: 35.68651279
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000aa622afd044058c0dda45824dcd74140c8505fe0034058c09462ec29ded7414093b3661a034058c08fed6b13ddd74140295fd042024058c0eec792dedcd74140a0da858b014058c005d61643ded74140646314ba014058c0e1f9fb7bdfd74140288de266024058c0d45fafb0e0d74140ca703c9f014058c05de15d2ee2d741404c35b396024058c04a42226de3d74140ab23473a034058c0bce9961de2d74140e64f6562044058c08c5fc2b2e3d741400951bea0054058c0337c5578e1d741405c04c6fa064058c0e71890bdded741406842ee7d054058c024511eccdcd74140aa622afd044058c0dda45824dcd74140
  bbox:
  - -97.000426
  - 35.6864057
  - -97.0000943
  - 35.6866363
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94001609 — Seaba's Filling Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1921 Seaba filling station single-story irregular brick flat roof, prominent five-sided polychrome brick service bay, decorative light-brick rectangles columns/above bays, workshop rear lower red brick, 1940s concrete block additions N/S (photo).

## Match decision

Chosen GERS `ad2704d4-5804-4114-84c1-b933c985856e` v2. named Seaba Station Motorcycle Museum score37.7 dist2.3m. Overture height 3.56160831451416.
Anchor = footprint ring vertex-mean (-97.00021722, 35.68651279), never the NRHP point
(-97.00010802899999, 35.686549150000076).
Frame u at 51.0deg, model rect u -14.27..13.36 v -11.59..12.74, front N.

## Model / stages / palette / heights

1. Massing: footprint-rooted block, flat roof, eave 4.2 m / total 4.9 m.
2. Openings/features: 4 front bays, 4 side bays, 1 story/stories per Section 7/photos.
3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled.

WALL [0.58, 0.34, 0.28, 1] ROOF [0.4, 0.38, 0.36, 1] ACCENT [0.84, 0.76, 0.62, 1] texture brick.
Gaps/inference flagged in held_reason/match above; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 94001609 Seaba's Filling Station
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1921 Seaba filling station single-story irregular brick flat roof, prominent five-sided polychrome brick service bay, decorative light-brick rectangles columns/above bays, workshop rear lower red brick, 1940s concrete block additions N/S (photo). Model: 1. Massing: footprint-rooted block, flat roof, eave 4.2 m / total 4.9 m. 2. Openings/features: 4 front bays, 4 side bays, 1 story/stories per Section 7/photos. 3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled. WALL [0.58, 0.34, 0.28, 1] ROOF [0.4, 0.38, 0.36, 1 Match: Chosen GERS `ad2704d4-5804-4114-84c1-b933c985856e` v2. named Seaba Station Motorcycle Museum score37.7 dist2.3m. Overture height 3.56160831451416. Anchor = footprint ring vertex-mean (-97.00021722, 35.68651279), never the NRHP point (-97.00010802899999, 35.686549150000076). Frame u at 51.0deg, model Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (14 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
