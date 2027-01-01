---
nrhp_ref: "99000774"
name: Graystone Hotel
state: minnesota
county: becker
city: Detroit Lakes
address: 119 Pioneer St.
gers_id: bad8e896-1d66-4980-a912-3f1765e28c35
gers_ids:
  - bad8e896-1d66-4980-a912-3f1765e28c35
overture_version: 3
status: held
held_reason: "awaiting independent judge; identity_held duplicate GERS shared with 01000748, sub-polygon inferred"
lon: -95.84593242
lat: 46.81904193
eave_height_m: 11.0
total_height_m: 11.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000774.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000774.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000774
sculpt: sculpt.py
anchor:
  lon: -95.84593242
  lat: 46.81904193
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000130000006a32e36d25f657c0f9b1930bdf684740adeea2f92df657c094a46b26df684740bf428b112ef657c0d272a087da684740e5a0df5229f657c0d8497d59da684740329a4b6029f657c026d98fb9d768474087bb1f5c26f657c0cda7339cd76847402ea1cc5026f657c09cd5a7c1d968474005847b0a25f657c0e49b12b5d9684740c3d9081f25f657c0399270c6d5684740c6c03a8e1ff657c0da2d138fd56847404f8d3cb51ff657c0fc1c1f2dce6847404d648b4924f657c061866b5ace6847402f1dce5724f657c0f1d6f9b7cb684740467efd101bf657c027d64e39cb68474075d487e41af657c0344b02d4d4684740746cf3b51df657c01a2bd615d868474044e5ba841ef657c08066101fd8684740cd83aa871ef657c0a3c629dfd86847406a32e36d25f657c0f9b1930bdf684740
  bbox: [-95.8465618, 46.8187019, -95.8453914, 46.81931]
---

# 99000774 — Graystone Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1916 main hotel + early-1900s annex remodelled 1927, three stories over basement, beige/grey-pebble brick upper floors, off-white ashlar ground floor with Greek fretwork, flat roofs with parapet/stone coping, two slightly projecting front bays with shouldered gablets, 6/1 upper windows with stone sills/spandrel diamonds, annex 8 paired 1/1 windows per upper floor with gablets, storefronts, entry canopy + marquee, rear T-wing, elevator shaft and chimney. Photo: front facade/annex viewed.

## Match decision

Chosen shared GERS score 115.0 point-in-footprint + name-sim 1.00 'Graystone Hotel', dist 0.0m, area 2463.6m2. DUPLICATE GERS with Holmes Block 01000748: footprint merges Block 6; Graystone modelled as north/west sub-polygon + rear wing box, Holmes as east/south. identity_held: subdivision inferred.
Anchor = footprint ring vertex-mean (-95.84593242, 46.81904193), never the NRHP point [-95.84634832399996, 46.81926933400007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 72.3x25.4 m frame (u at 0°), roof/tower/porch massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/canopy/steps, dormers/gablets as documented; lettering/signage text not modelled.

Heights eave 11.0 m / total 11.9 m from story count, nomination dimensions and photo proportion.
Palette wall [0.76, 0.68, 0.55, 1] roof [0.28, 0.27, 0.27, 1] accent [0.88, 0.84, 0.74, 1] texture brick, from documented materials.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.
