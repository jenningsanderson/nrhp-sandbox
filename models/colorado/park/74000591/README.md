---
nrhp_ref: 74000591
name: Summer Saloon
state: colorado
county: park
city: Fairplay
address: 3rd and Front Sts.
gers_id: 700b5cbd-bc37-4c1c-9001-a8622e02478b
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.00486755
lat: 39.2250766625
eave_height_m: 4.6
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74000591.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74000591.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74000591
sculpt: sculpt.py
anchor:
  lon: -106.00486755
  lat: 39.2250766625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000D70F560850805AC020274C18CD9C43406083CF204F805AC01FAB4A11CF9C4340E361EB634F805AC049861C5BCF9C434007697C154F805AC0E3303D06D09C434048CB37914F805AC0A72CF98ED09C4340E3EB21D04F805AC04E716605D09C4340C5D2760250805AC042959A3DD09C43407D3782F950805AC06D623722CE9C4340D70F560850805AC020274C18CD9C4340
  bbox:
  - -106.0049423
  - 39.225009
  - -106.0048269
  - 39.2251147
publishable: false
footprint_problem: unverified-identity
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 74000591 — Summer Saloon

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Nomination + Photo 1 viewed: one-story false-front stone saloon simulated cut stone tinted mortar, three-bay pier/spandrel facade entablature frieze wood box cornice date stone, flat/sloped roof, large storefront windows central double door.

## Match decision

weak nearest score7 dist33m 59m2/11x6.1m; alternatives 39m smaller, size convergence flagged.
Chosen GERS `700b5cbd-bc37-4c1c-9001-a8622e02478b` v1, score 7.3, dist 32.7 m,
area 59 m², margin 6.0, sources OpenStreetMap, Overture height None, name None, evidence [].
Anchor = footprint ring vertex-mean (-106.00486755, 39.2250766625), never the NRHP point [-106.00520503099995, 39.22482895500008].

## Model / stages / palette / heights

1. Massing: footprint-rooted 11.0×6.1 m block (u at 54.4°, front +v), flat roof, 1 story.
2. Openings/features: 3 front/back bays, 2 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 4.6 m / total 5.6 m — one-story false-front/photo.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 74000591 Summer Saloon (park County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3/2/2.5/3.5/3 = 2.80
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: three-bay pier/spandrel storefront with large windows and central double door absent — single oversized door on blank wall; entablature/date stone token
footprintProblem: unverified-identity — weak match 33m away
