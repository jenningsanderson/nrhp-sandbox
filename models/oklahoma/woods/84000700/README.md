---
nrhp_ref: "84000700"
name: Branson Building
state: oklahoma
county: woods
city: Alva
address: 531 Barnes St.
gers_id: 5ac2ae16-6e76-40e7-9973-3e97142979e6
overture_version: 4
status: held
held_reason: "awaiting judge; identity_held merged duplicate GERS with Stine, NW sub-block inferred"
lon: -98.66740788
lat: 36.80334520
eave_height_m: 8.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000700.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000700.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000700
sculpt: sculpt.py
anchor:
  lon: -98.66740788
  lat: 36.80334520
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000efbb3324b8aa58c0999aa9b5d5664240d90f0c7bb5aa58c06f1bfcb3d5664240cdee247db5aa58c0c0bcb66dce6642404d0e44bbafaa58c0d8fe8469ce664240f90fe9b7afaa58c0b3f798fedb66424094675e0ebbaa58c0efb32506dc66424088467710bbaa58c023b836f9d2664240a1bc8fa3b9aa58c08ef85ff8d26642406b1cfba3b9aa58c0e877abf8d06642404edb7525b8aa58c054b8d4f7d0664240efbb3324b8aa58c0999aa9b5d5664240
  bbox: [-98.6676675, 36.8031742, -98.666975, 36.8035896]
---

# 84000700 — Branson Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge review, no geometry).
Stage 5 (fix round): 12 narrow upper windows (6 N + 6 W) with pilaster strips, bias corner entrance, storey band, side/rear upper windows, dark-red brick + dark glass; addressing judge largest discrepancy. Footprint/identity flags unchanged.
Status held: below judge pass bar (stage-3 scores 2/3/2/2/2 = 2.2, HELD); stage-5 fix done, awaiting re-judge. No new judge scores claimed.

## Evidence

Section 7 read; Photos PDF viewed (from NW). 1905 two-storey business-block Branson Building, flat roofline bordered with brick frieze, twelve narrow rectangular upper windows each framed by pilaster strips, ten very large tall lower windows (15ft first-floor ceilings), corner entrance on the bias, handsome dark-red masonry, no other decoration.

## Match decision

Chosen GERS `5ac2ae16-6e76-40e7-9973-3e97142979e6` v4, score 90.0, dist 0.0 m,
area 2282.7 m², sources Microsoft ML Buildings. score 90 point-in 2283m2 merged block shared with Stine Building; modelled as NW sub-block at NRHP point, merged mass excluded, identity_held duplicate GERS.
Anchor = footprint ring vertex-mean (-98.66740788, 36.80334520), never the NRHP point
(-98.66742850899999, 36.80350032100006).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°,
   u -18.0..4.0 m, v 7.0..27.0 m), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, pilasters/columns, chimneys, porch/canopy/sign
   boards as documented; lettering not modelled.

Heights eave 8.2 m / total 9.0 m from nomination form and photo
proportion. Palette WALL [0.4, 0.19, 0.15, 1] (deepened stage-5) / ROOF [0.3, 0.28, 0.27, 1] / ACCENT [0.15, 0.19, 0.24, 1] (dark glass, stage-5),
texture brick. Gaps/inference flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm. Mapillary not used.
