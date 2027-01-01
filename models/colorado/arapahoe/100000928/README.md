---
nrhp_ref: 100000928
name: Jamaica Primary School
state: colorado
county: arapahoe
city: Aurora
address: 800 Jamaica St.
gers_id: ae3893fd-3b94-462d-8128-252e1b93771d
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.862684648
lat: 39.729039656
eave_height_m: 4.2
total_height_m: 4.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100000928.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100000928.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100000928
sculpt: sculpt.py
anchor:
  lon: -104.862684648
  lat: 39.729039656
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001A000000B02605CC32375AC00420EEEA55DD4340B02605CC32375AC0FD2E6CCD56DD4340AB97DF6932375AC0686F95CC56DD43404B789D6832375AC0F6EFFACC59DD434000F03E7D3A375AC0C66B5ED559DD43402A6FEC7E3A375AC027AE19CF56DD4340063DE5E239375AC092EE42CE56DD4340FA1BFEE439375AC0FADF00E951DD434059C576523A375AC08F9FD7E951DD4340EE844D533A375AC09696917A4FDD4340593B40E639375AC09696917A4FDD4340EEFA16E739375AC0146289624DDD434024E3625639375AC07FA2B2614DDD43408302A55739375AC0984C158C4ADD43407227220D38375AC0F24F5F854ADD4340A98E0BBD34375AC08C14257C4ADD4340DF2EA0BC34375AC05110E1044BDD43404ACE893D34375AC0BC500A044BDD4340214FDC3B34375AC05B9885764EDD4340B776476B31375AC09C5901744EDD4340B776476B31375AC0C6EC1B4E4FDD43409FAA420331375AC0312D454D4FDD4340408B000231375AC0F4DA11F351DD4340E46FD63B37375AC09BD7C7F951DD4340BAF0283A37375AC0ECDD1FEF55DD4340B02605CC32375AC00420EEEA55DD4340
  bbox:
  - -104.8629453
  - 39.7288356
  - -104.8623662
  - 39.729304
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 2.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100000928 — Jamaica Primary School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF not digitized (text-only))

Section 7 read, Photos PDF placeholder/not digitized (text-only): mid-century flat-roof single-story school, irregular courtyard layout, steel frame brick facing, large bands of windows, minimal ornament, classroom exterior doors, multi-purpose room.

## Match decision

score47 dist8m name Jamaica Elementary margin38; 1656m2 courtyard school footprint.
Chosen GERS `ae3893fd-3b94-462d-8128-252e1b93771d` v1, score 46.6, dist 8.4 m,
area 1656 m², margin 37.3, sources OpenStreetMap, USGS Lidar, Overture height 5.2, name 'Jamaica Elementary', evidence ['dist 8.4m', "name-sim 0.60 'Jamaica Elementary'"].
Anchor = footprint ring vertex-mean (-104.862684648, 39.729039656), never the NRHP point [-104.86262867699998, 39.72937948800006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 49.6×51.7 m block (u at -0.1°, front +v), flat roof, 1 story.
2. Openings/features: 10 front/back bays, 8 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 4.2 m / total 4.6 m — Overture 5.2m; eave 4.2 parapet 4.6 single-story form.
Gaps/inference: courtyard plan simplified to footprint rectangle; window bands as wide windows. Mapillary not used.

## Judge reviews

# Independent judge — 100000928 Jamaica Primary School (arapahoe County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text-only — Photos PDF not digitized); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 2.5/3/2/3.5/3.5 = 2.90
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: irregular courtyard school simplified to solid flat-roof square slab; large window bands reduced to small regular windows vs text
footprintProblem: none
