---
nrhp_ref: "70000536"
name: Overholser House
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 405 Northwest 15th St.
gers_id: 64202e86-b05a-4155-ae88-56f8a4f52b2c
overture_version: 2
status: held
held_reason: "awaiting judge"
lon: -97.51931182
lat: 35.48520079
eave_height_m: 9.6
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/70000536.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/70000536.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/70000536
sculpt: sculpt.py
anchor:
  lon: -97.51931182
  lat: 35.48520079
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000002600000023d7f26f3c6158c0fd4ffeee1dbe41405877876f3c6158c04ad3a0681ebe41409ff53af33c6158c0f6d445651ebe4140ab2a8fc93d6158c079573d601ebe41408dccc8c53d6158c0682096cd1cbe4140514f1f813f6158c0d965aec21cbe4140eb13e5773f6158c05ee0a8cb18be414086376bf03e6158c0b2de03cf18be414086376bf03e6158c06b60504b18be41400a302c7f3e6158c0d6a0794a18be41409fef02803e6158c053dc025317be414034283f4e3d6158c0959d7e5017be4140d508fd4c3d6158c09a6e23af18be4140e75f819e3c6158c0c4edd0b018be41407c3661b13c6158c00595a76219be41403a5edca13c6158c00595a76219be41403a5edca13c6158c0645529e219be4140829a10293c6158c0cf9552e119be4140829a10293c6158c058ef26ae19be4140be1182fa3b6158c0db430c8519be4140535e2ba13b6158c04684358419be4140d6b210783b6158c0eddc0fd319be4140ff31be793b6158c058d581621abe414070a5e8923b6158c0643b84961abe4140a6457d923b6158c08de843bc1abe41407d2590123b6158c0f8286dbb1abe4140e865b9113b6158c0e6d1e8691bbe4140a05a33e83a6158c0e6d1e8691bbe4140d6fac7e73a6158c0f72235481cbe414000a8870d3b6158c08ce20b491cbe414059abd1063b6158c0ceffab8e1cbe414071ed9f023b6158c0a4dc22d51cbe4140dc2dc9013b6158c00f79701c1dbe414006ad76033b6158c0e555e7621dbe4140b8ca13083b6158c0bb325ea91dbe4140f486a00f3b6158c0fd4ffeee1dbe4140175d83633b6158c0d3d050ed1dbe414023d7f26f3c6158c0fd4ffeee1dbe4140
  bbox:
  - -97.519501
  - 35.4850865
  - -97.5192203
  - 35.485303
---

# 70000536 — Overholser House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1903 Overholser Mansion, three-story+basement Chateauesque, buff brick quoins, stone foundation, hipped clay-tile roof with gabled dormers each elevation (pediment/dentils/Ionic columns), eight-sided SE tower on east facade with stained-glass transoms, belt courses. Photos viewed: turret, wraparound porch, steep hip.

Cache: `cache-ok7-5/70000536-Text.pdf` + `70000536-Photos.pdf` (sequential fetch, no 429).
Mapillary not used.

## Match decision

chosen GERS 64202e86-b05a-4155-ae88-56f8a4f52b2c v2, score 90.0, dist 0.0m, area 406m2, sources ['Esri Community Maps', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'], margin 73.7 over next candidate. awaiting judge
Anchor = footprint ring vertex-mean (-97.51931182, 35.48520079), never the NRHP point
(-97.51931957299996, 35.485202181000034). Model frame u at -89.1°, model 23.9×25.4 m
centred (0.6, -4.4) in footprint frame.

## Model / stages / palette / heights

1. Massing: footprint-rooted block/prism per nomination form and roof.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented;
   lettering not modelled.

Heights eave 9.6 m / total 13.2 m from nomination
stories/dimensions and photo proportion. Wall [0.78, 0.68, 0.52, 1], roof
[0.55, 0.32, 0.26, 1], accent [0.85, 0.82, 0.76, 1], texture brick.
Gaps/inference flagged in held_reason and evidence above; unseen elevations
follow the documented rhythm.

5. Judge fix (stage 5): tower/belfry arched opening and pyramidal cap centred on front; central entry-porch gable and entablature over existing porch columns; cornice/parapet cap band with dentil/bracket course; pilaster/buttress strips at front corners and centre. Addresses judge's largest discrepancy ("openings regularised and secondary documented detail simplified vs nomination/photo") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.
