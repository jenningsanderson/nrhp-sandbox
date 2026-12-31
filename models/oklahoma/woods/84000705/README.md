---
nrhp_ref: "84000705"
name: Central National Bank
state: oklahoma
county: woods
city: Alva
address: 401 College Ave.
gers_id: 661f43fa-f10b-4a88-8f2f-1873d9891c19
overture_version: 4
status: held
held_reason: "awaiting judge; identity_held merged duplicate GERS College Ave row, sub-block inferred"
lon: -98.66736982
lat: 36.80434422
eave_height_m: 7.8
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000705.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000705.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000705
sculpt: sculpt.py
anchor:
  lon: -98.66736982
  lat: 36.80434422
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000013000000661d4421b8aa58c0a041f971ea664240723e2b1fb8aa58c02504abeae5664240051ac7a3afaa58c08a3fe5f3e566424088b3c7b0afaa58c0ab9910ce02674240906edffeb7aa58c0465ed6c402674240d12f5bfcb7aa58c03d6cd8a5fc664240673d21e0b5aa58c067eb85a7fc664240fcfcf7e0b5aa58c0d7fc5305fe664240d940bad8b4aa58c06cbc2a06fe6642404481e3d7b4aa58c002f8020efc664240ba049612b8aa58c01a3ad109fc664240d146640eb8aa58c0a76f3e1af36642407316516eb6aa58c0d1eeeb1bf3664240de567a6db6aa58c09ce16135f16642403d878d0db8aa58c07362b433f166424049a8740bb8aa58c09ff3098fec664240de9b95a3b6aa58c034b3e08fec66424049dcbea2b6aa58c0cac0a673ea664240661d4421b8aa58c0a041f971ea664240
  bbox: [-98.6674884, 36.8038915, -98.6669702, 36.8047731]
---

# 84000705 — Central National Bank

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge review, no geometry).
Stage 5 (fix round): 8 semi-elliptical arched upper windows + pilaster strips on west front, recessed door between plate glass, side windows, deepened brick + dark glass; addressing judge largest discrepancy. Footprint/identity flags unchanged.
Status held: below judge pass bar (stage-3 scores 3/3/2/2/2 = 2.4, HELD); stage-5 fix done, awaiting re-judge. No new judge scores claimed.

## Evidence

Section 7 read; Photos PDF viewed (from NE, Harmon & Sutters/Tanner). 1901 two-storey business-block Central National Bank, flat roofline brick frieze, narrow red-brick pilaster strips framing upper walls, eight narrow upper windows with semi-elliptical arches and flat sills, four large square plate-glass lower windows, slightly recessed wooden door, permanent cantilevered awning dividing storeys.

## Match decision

Chosen GERS `661f43fa-f10b-4a88-8f2f-1873d9891c19` v4, score 90.0, dist 0.0 m,
area 4268.8 m², sources Microsoft ML Buildings. point in/at west edge of 4269m2 merged College Ave block shared by 401/403/405-407/409 College; modelled as west-front sub-block in address order S-to-N, merged rear mass excluded, identity_held duplicate GERS. score 90.
Anchor = footprint ring vertex-mean (-98.66736982, 36.80434422), never the NRHP point
(-98.66742499399999, 36.80431164200007).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°,
   u -10.0..12.0 m, v -18.0..-8.0 m), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, pilasters/columns, chimneys, porch/canopy/sign
   boards as documented; lettering not modelled.

Heights eave 7.8 m / total 8.6 m from nomination form and photo
proportion. Palette WALL [0.46, 0.24, 0.17, 1] (deepened stage-5) / ROOF [0.32, 0.3, 0.29, 1] / ACCENT [0.15, 0.19, 0.24, 1] (dark glass, stage-5),
texture brick. Gaps/inference flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm. Mapillary not used.
