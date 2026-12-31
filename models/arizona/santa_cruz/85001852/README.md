---
nrhp_ref: "85001852"
name: Bowman Hotel
state: arizona
county: santa_cruz
city: Nogales
address: 314--316 Grand Ave.
gers_id: 0f5e3d23-7ee5-44a1-94f3-5a4bc8f71c9a
overture_version: 1
status: held
held_reason: "awaiting judge; merged footprint shared with Burton Building 85001848, south half modelled"
lon: -110.94007063
lat: 31.33712230
eave_height_m: 10.8
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001852.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001852.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001852
sculpt: sculpt.py
anchor:
  lon: -110.94007063
  lat: 31.33712230
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000081fee7d525bc5bc05be37d665a563f40bb63b14d2abc5bc01c9947fe60563f4006c4dace2dbc5bc07a2af1ca3f563f40e4277a852abc5bc06b5bde663b563f4081fee7d525bc5bc05be37d665a563f40
  bbox:
  - -110.9402959
  - 31.3368439
  - -110.9398093
  - 31.3374175
---

# 85001852 — Bowman Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing the judge's largest discrepancy; awaiting independent re-judge. No new scores claimed.

## Evidence

Text PDF not digitized; inventory form+photo in Photos PDF viewed. 1917 Bowman Hotel, 3-story 90x70ft glazed fired-brick commercial/hotel, flat built-up roof, artstone decorative cornice with enriched cresting border, artstone pilaster capitals and cartouches at attic, central entry with aluminum storefront door, two symmetrical storefronts with display windows, upper windows obscured by wood sheathing in 1984 photo.

## Match decision

Chosen GERS `0f5e3d23-7ee5-44a1-94f3-5a4bc8f71c9a` v1, score 35.9, dist 4.1 m,
area 1438.4 m², sources OpenStreetMap. Score35.9 dist4.1m area1438.4m2 merged Burton+Bowman Hotel footprint (duplicate GERS with 85001848 flagged); only south 30m half modelled here as 3-story block, openings on that block's front wall only. 852.1m2 candidate south-west rejected as neighbour.
Anchor = footprint ring vertex-mean (-110.94007063, 31.33712230), never the NRHP point
(-110.94004144199994, 31.33685286900004).

## Model / stages / palette / heights

1. Massing: south-half 3-story block of merged footprint, flat roof/parapet.
2. Openings/features: two storefronts + central entry, upper window bays on front wall.
3. Refinement: artstone cornice/cresting band, pilaster strips, cartouche discs.
5. Fix round (stage-5): south-half block resized to documented 90×70 ft (27.4×21.3 m) starting exactly at the u=-2 party line shared with Burton, seam pilaster marking the merged-footprint split; enriched cresting border and pilaster capitals added. Regression check vs stage-3: no added complexity without evidence; openings verified on modelled walls, regular window rhythm retained, silhouette details (dome/pediment/gable vs spire, signage lettering omitted, chimneys/dormers only as documented) checked.

Openings are placed only on the modelled wall segments named in `sculpt.py`
(block u[-2,25.4] v[-10.65,10.65] m, u at -110°),
not on the full footprint bounding box. Heights eave 10.8 m / total 11.6 m:
Eave 10.8m three-story, cornice total 11.6m photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos
(or the inventory form in the Photos PDF where Text is not digitized) were sufficient.
