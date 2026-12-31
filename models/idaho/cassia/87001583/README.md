---
nrhp_ref: '87001583'
name: Cassia County Courthouse
state: idaho
county: cassia
city: Burley
address: Fifteenth St. and Overland Ave.
gers_id: 7316db1b-dd34-4bf8-b1d5-f2d6e81db1a0
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -113.792700442
lat: 42.534531208
eave_height_m: 9.0
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001583.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001583.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001583
sculpt: sculpt.py
anchor:
  lon: -113.792700442
  lat: 42.534531208
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000e277d32dbb725cc00839944671444540aadf3b20bf725cc07fb1ad557144454015376e31bf725cc09be9b9e0674445404db8fc2cbb725cc08fb1c9d06744454023394f2bbb725cc0590e9997684445403c50a73cba725cc006103e94684445407d11233aba725cc0a601cd316a444540479c0425bb725cc0f9ff27356a4445401d1d5723bb725cc08e017e326b4445402fd0ffbcba725cc06482d0306b444540b252f7b7ba725cc098d1d9136e444540f4b4b233bb725cc0b6ea84e16d444540e277d32dbb725cc00839944671444540
  bbox:
  - -113.7929195
  - 42.5344182
  - -113.7926164
  - 42.5347087
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87001583 — Cassia County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1939 WPA Art Deco Cassia County Courthouse, detached rectangular, inset central entry bay three stories tall (tower-like) flanked by three-bay two-story wings, raised basement, concrete veneered red brick common bond, flat roof, cream terra cotta foliate/geometric decoration at outset pilaster tops, perimeter capping course, entry surround and two inset panels above entrance (upper 'Cassia County' pale aqua glaze, lower geometric bas relief; lettering not modelled), wingspread eagle/date 1939 terra cotta at doorway, basketweave bond around entry panels, outset soldier-row lintels, alternating outset stretcher pattern between floors in several bays, Art Deco lamps either side of entry, round windows in second and sixth bays of seven-bay front. Photo 1 viewed (front tower left, wing side right, round window, terra cotta panels).

## Match decision

Point-in-footprint + exact name 'Cassia County Courthouse', corrected score 115.0, dist 0.0 m, area 683.0 m2, 24.9x32.1 m with east entry protrusions; front taken as east face. Margin over next candidate (0.0).
Chosen GERS `7316db1b-dd34-4bf8-b1d5-f2d6e81db1a0` v3, corrected score 115.0, dist 0.0 m,
area 683.0 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-113.792700442, 42.534531208), never the NRHP point
(-113.79266016399998, 42.534522269000036).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u=east, v=north),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 9.0 m / total 12.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps: Eagle/lettering/lamps simplified; terra cotta panels as trim slabs; side/rear openings follow rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Awaiting independent judge. No judge scores claimed.

## Stage-5 fix (2026-12-30)

Stage-5 fix: plain low block over the east entry protrusions removed -- SE protrusion demoted to a low terrace plinth so the south-east wing and its bays read again; blank entry-tower slab articulated with pilasters and caps, entry surround, two terra-cotta panels (lettering not modelled), basketweave bond strips, eagle slab, round window and Art Deco lamps; front/side windows given flat soldier-row lintels; invented full side/rear grids replaced with sparse irregular openings. Seven-bay front and round windows in bays 2 and 6 retained.

`rounds/stage-5.gltf` = corrected `candidate.gltf`; awaiting independent re-judge. Held status and judge scores unchanged; no JUDGE.md/index edits.

## Stage-6 fix (2026-12-30)

Stage-6 fix: Seven-bay front rotated 180 degrees to face west per views-from-SW/W captions, inside the same footprint: wing front plane inset so entry tower/steps/lamps sit inside the west outline, east protrusions demoted to low rear terrace plinths, east rear face sparse; blank entry-surround slab replaced with a frame surround, doors/eagle proud of it. Regression: round windows bays 2/6, terra-cotta panels, basketweave, lamps and soldier-row lintels retained on the west front.

`rounds/stage-6.gltf` = corrected `candidate.gltf`; awaiting independent re-judge. Held status and judge scores unchanged; no JUDGE.md/index edits.
