---
nrhp_ref: "82002979"
name: Lake Benton Opera House and Kimball Building (Boundary Increase)
state: minnesota
county: lincoln
city: Lake Benton
address: Benton St.
gers_id: 3696eef0-6520-4a35-a66f-ba4dad76e937
overture_version: 2
status: held
held_reason: "awaiting independent judge; identity_held: DUPLICATE shared GERS with 77000753 (same merged Opera+Kimball footprint), this ref is the boundary increase covering both buildings"
lon: -96.28630797
lat: 44.26075532
eave_height_m: 8.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002979.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002979.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002979
sculpt: sculpt.py
anchor:
  lon: -96.28630797
  lat: 44.26075532
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e3d17c84501258c0d6f8f13c5d214640064c3b90501258c056911b8f63214640c3781739551258c0f788e29f63214640d49eed2c551258c0e230e24c5d214640e3d17c84501258c0d6f8f13c5d214640
  bbox: [-96.2864516, 44.2606579, -96.2861644, 44.2608528]
---

# 82002979 — Lake Benton Opera House and Kimball Building (Boundary Increase)

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Boundary increase adding Kimball Building to 1896 Opera House: together two-story red brick rectangle, common cornice, checkerboard frieze. Opera west: 3-part entry, 4 brick piers stone capitals, arched windows, balcony doors+3-part window, wood balcony iron rail. Kimball east: dry-goods store, 2 irregular sections divided by brick pilaster, flush entrance, oversized storefront windows covered stucco (white-painted lower in photos), upper windows. Photos front viewed.

## Match decision

Chosen GERS `3696eef0-6520-4a35-a66f-ba4dad76e937` v2, score 118.5, dist 0.0 m,
area 487.2 m², sources OpenStreetMap, Microsoft ML Buildings. score 118.5 point-in-footprint + name, dist 0.0m, area 487m2, margin 88.2; DUPLICATE GERS 3696eef0 shared with 77000753. This boundary-increase ref covers BOTH buildings in the footprint, modelled full width with opera/Kimball division at documented 48ft opera width inferred; identity_held for division line only.
Anchor = footprint ring vertex-mean (-96.28630797, 44.26075532), never the NRHP point [-96.28638974199998, 44.26071586200004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 22.7×21.3 m frame (u at -0.5°),
   roof/massing per nomination (see sculpt.py Stage 1).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos (Stage 2).
3. Refinement: trim/bands, porch/balcony/portico, chimneys, signs as documented
   (Stage 3); lettering not modelled.

Palette wall [0.56, 0.31, 0.25, 1] / roof [0.36, 0.34, 0.33, 1] / accent [0.84, 0.76, 0.58, 1],
texture brick. Heights eave 8.2 m / total 8.8 m
from nomination + photo proportion. Gaps/inference flagged in held_reason and
match decision; unseen elevations follow documented rhythm.
