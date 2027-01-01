---
nrhp_ref: '00001655'
name: Mann School No. 2
state: iowa
county: Monona
city: Moorhead
address: Oak Ave, 3.5 mi. NW of Preparation Canyon State Park entrance
gers_id: b6b91234-4806-435a-9cb2-f03bbe05195c
status: finished
held_reason: null
footprint_problem: none
lon: -95.95337500
lat: 41.92992100
eave_height_m: 3.5
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001655.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001655.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001655
quality:
  verdict: PASS
  score: 3.70
  mean: 3.70
  scores: {massing_roof: 4.0, openings_bays: 3.5, features: 3.5, materials_color: 3.5, footprint_fit: 4.0}
  footprint_fit: 4.0
  footprint_problem: none
  held_reason: null
  review_status: "independent judge (did not sculpt), 2026-12-31 Iowa W3-12; agent c3fc3f30-19a8-4930-8298-aa8b7a14c980"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -95.95337500
  lat: 41.92992100
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 0103000000010000000500000039622d3e05fd57c0c66cc9aa08f7444039622d3e05fd57c05070b1a206f744404087f9f202fd57c05070b1a206f744404087f9f202fd57c0c66cc9aa08f7444039622d3e05fd57c0c66cc9aa08f74440
publishable: true
---

# 00001655 - Mann School No. 2

Bespoke sculpt.py (no arguments, writes candidate.gltf beside itself; clean
final script). Rounds: rounds/stage-1.gltf (massing), stage-2.gltf
(+openings/features), stage-3.gltf (+materials/refinement = candidate).
render.png via pipeline/render_gltf_png.py, compared with nomination photos.
No generic generator, no photo textures. Mapillary not needed (NPS photos
sufficient). Status: **finished**, verdict **PASS** (independent judge, did not sculpt, 2026-12-31 Iowa W3-12).

## Evidence (nomination Section 7 read; photos viewed)

1884 one-room country school, standard rectangular form, 1920s east-end cloakroom/basement-stair addition, cement-block foundation over clay base, traditional gable roof, weatherboard siding, bank of 4 windows north and south (4/4 double-hung evenly spaced on original building, one window on extension), weathered cedar shingles, single door into cloakroom, outside basement entrance. Photos: white weatherboard, gable-end door, 4 tall side windows, brick chimney at gable, small stove pipe.

## Match decision

Top candidate point-in-footprint 80.0 m2 rectangle 11.6x6.9 m, fits school+addition; modelled full outline, addition as east 3 m. Candidate score 90.0, dist 0.0 m, area
80.0 m2. footprint_problem: **none**. Anchor unverified.

## Stages

1. Massing per evidence above.
2. Openings/features per evidence above.
3. Materials/refinement: foundation/cornice/trim bands, palette wall
[0.9, 0.87, 0.8, 1], roof [0.45, 0.4, 0.36, 1], accent [0.4, 0.32, 0.26, 1], texture clapboard.
Eave 3.5 m, total 5.8 m (photo proportion).

## Gaps

Door end (west gable in photo vs cloakroom east in text) - both doors shown; interior blackboard/desks not modelled.
