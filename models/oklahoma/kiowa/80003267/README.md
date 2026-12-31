---
nrhp_ref: "80003267"
name: Hobart Public Library
state: oklahoma
county: kiowa
city: Hobart
address: 200 S. Main St.
gers_id: eeec8b3d-1815-4a67-aba9-58e3018bd724
overture_version: 4
status: held
held_reason: awaiting judge; merged GERS shared with 78002240, north-west portion only
lon: -99.09273676
lat: 35.02617743
eave_height_m: 5.6
total_height_m: 6.15
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003267.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003267.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003267
sculpt: sculpt.py
anchor:
  lon: -99.09273676
  lat: 35.02617743
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000cbe9fc25f3c558c08bb5094158834140784a62a4f2c558c02075e04158834140c52cc59ff2c558c024d5777e5183414063d8bc05edc558c01ed088885183414016f6590aedc558c04ac67b1f588341401610ff55ecc558c0df855220588341400aef1758ecc558c0fb08579b5a8341407cdba73eebc558c0ba47db9d5a834140a55a5540ebc558c00c2659e25c834140a8ffacf9f1c558c053ecc3d55c834140319e9cfcf1c558c0feadae5461834140a786472cf3c558c03f6f2a5261834140cbe9fc25f3c558c08bb5094158834140
  bbox: [-99.0929671, 35.0259245, -99.0924832, 35.0264078]
---

# 80003267 — Hobart Public Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1912 Carnegie library, one story+basement, approx 58x32 ft, faces west, red face brick, cut-stone entry/belt courses/bracketed terra-cotta cornice, plain parapet hiding low-pitched roof, cartouche 'CARNEGIE LIBRARY' over entry, triple windows either side of entry, short high double-sash windows other sides, covered basement stair south wall; photo viewed.

## Match decision

Chosen GERS `eeec8b3d-1815-4a67-aba9-58e3018bd724` v4, score 90.0, dist 0.0 m,
area 1444.9 m², sources Microsoft ML Buildings.
score 90 point-in-footprint but same MERGED GERS eeec8b3d as Hobart City Hall (78002240); north-west block of outline approx 7x15 m modelled as library portion (documented 9.8x17.7 m); identity_held merged/shared GERS.
Anchor = footprint ring vertex-mean (-99.09273676, 35.02617743), never the NRHP point
(-99.09296042099999, 35.02628518800003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 9.8×17.7 m block (centre offset -17.5,17.5 m from anchor), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/belfry/towers/steps as documented; lettering not modelled.
5. Judge fix (stage 5): Stage 5 fix: block shrunk to the 6.6x15.2 m north-west portion of the merged footprint; plain parapet now partly hides a low-pitched roof set inside it; front windows recoded as documented triple windows; south basement stair lowered with door/window.

Heights eave 5.6 m / total 6.4 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.
