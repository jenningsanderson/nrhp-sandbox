---
nrhp_ref: "84000707"
name: Kavanaugh and Shea Building
state: oklahoma
county: woods
city: Alva
address: 403 College Ave.
gers_id: 661f43fa-f10b-4a88-8f2f-1873d9891c19
overture_version: 4
status: held
held_reason: "awaiting judge; identity_held merged duplicate GERS College Ave row, sub-block inferred"
lon: -98.66736982
lat: 36.80434422
eave_height_m: 7.8
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000707.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000707.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000707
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

# 84000707 — Kavanaugh and Shea Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge review, no geometry).
Stage 5 (fix round): 6 arched upper windows with stone sills + pilasters on west front, entry door, side windows, deepened brick + dark glass; addressing judge largest discrepancy. Footprint/identity flags unchanged.
Status held: below judge pass bar (stage-3 scores 3/3/2/2/2 = 2.4, HELD); stage-5 fix done, awaiting re-judge. No new judge scores claimed.

## Evidence

Section 7 read; Photos PDF viewed (from east, altered storefront). 1901 two-storey commercial Kavanaugh and Shea (Tanner) Building sharing bank's frieze style/level, semi-elliptical arched upper windows, pilaster strips, small stone crenellation above roofline frieze, contrasting stone upper sills, street level glass with marble-veneer frame (recent alteration). Exact-name OSM footprint 102m north rejected as wrong block (by Hotel Bell/Flynn row); address order places 403 between 401 and 405 in merged block.

## Match decision

Chosen GERS `661f43fa-f10b-4a88-8f2f-1873d9891c19` v4, score 90.0, dist 0.0 m,
area 4268.8 m², sources Microsoft ML Buildings. point in/at west edge of 4269m2 merged College Ave block shared by 401/403/405-407/409 College; modelled as west-front sub-block in address order S-to-N, merged rear mass excluded, identity_held duplicate GERS. score 90 point-in merged; named candidate rejected, see evidence.
Anchor = footprint ring vertex-mean (-98.66736982, 36.80434422), never the NRHP point
(-98.66742503299997, 36.80430262700003).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°,
   u -10.0..12.0 m, v -8.0..2.0 m), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, pilasters/columns, chimneys, porch/canopy/sign
   boards as documented; lettering not modelled.

Heights eave 7.8 m / total 8.6 m from nomination form and photo
proportion. Palette WALL [0.48, 0.26, 0.18, 1] (deepened stage-5) / ROOF [0.32, 0.3, 0.29, 1] / ACCENT [0.15, 0.19, 0.24, 1] (dark glass, stage-5),
texture brick. Gaps/inference flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm. Mapillary not used.
