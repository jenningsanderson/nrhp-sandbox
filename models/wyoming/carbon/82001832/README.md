---
nrhp_ref: '82001832'
name: Medicine Bow Union Pacific Depot
state: wyoming
county: Carbon
city: Medicine Bow
address: 405 Lincoln Hwy.
gers_id: 468348a5-10a5-451c-b376-054da1aebf7d
status: finished
held_reason: null
footprint_problem: none
footprint_evidence: named candidate 468348a5 "Medicine Bow Museum" (point-in-footprint,
  324.3 m2, height 4.46 m, OpenStreetMap+Microsoft ML, score 104.7, name-sim 0.59)
  rectangle 29.9x10.8 m incl. flared eave overhang; walls inset accordingly; south
  bay and west platform modelled from Section 7/photos
lon: -106.2004187
lat: 41.8952172
eave_height_m: 3.7
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001832.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001832.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001832
sculpt: sculpt.py
anchor:
  lon: -106.2004187
  lat: 41.8952172
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 2
  wkb: 010300000001000000050000003c48f4d7d08c5ac04d5eae8f98f24440747973b8d68c5ac08fddaa9097f244406f18607ad68c5ac031b3cf6394f2444036e7e099d08c5ac0ef33d36295f244403c48f4d7d08c5ac04d5eae8f98f24440
  bbox:
  - -106.2006055
  - 41.8951535
  - -106.200232
  - 41.8952808
publishable: true
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001832 - Medicine Bow Union Pacific Depot

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 3, cmp-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING-JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-30; Section 7 read, photos viewed (west and north faces looking southeast, west face looking northeast with MEDICINE BOW sign, platform and freight door). Single-story white clapboard rectangular depot (1912, Union Pacific), hip roof with red baked-clay shingles, flared eaves on large stylized brackets, 1/1 wood windows evenly spaced along the sides, chimneys from the eastern hip and the centre of the decorative flashing ridge, platform on the west narrow end, bay window on the south long side so the station master could see trains on tracks 75-100 ft south, concrete foundation; west half baggage/office/waiting room, east half station-master quarters.

## Match decision / footprintProblem evidence

`wyoming-matches.json` records[82001832] top candidate 468348a5-10a5-451c-b376-054da1aebf7d v2 named "Medicine Bow Museum" (OpenStreetMap + Microsoft ML Buildings, point-in-footprint, 324.3 m2, height 4.46 m, score 104.7, name-sim 0.59); outline is a 29.9x10.8 m rectangle rotated 6.5 deg, consistent with the long depot plus flared-eave overhang, so walls are inset ~0.75 m. footprintProblem: `none`. Anchor is the footprint ring vertex-mean, unverified.

## Stages

1 Massing: long clapboard block, flared-eave hip roof, south bay, west platform. 2 Openings/features: evenly spaced 1/1 windows and doors both long sides, bay windows, west freight door with transom, eave brackets, two chimneys. 3 Materials: concrete foundation band, eave band, corner boards, MEDICINE BOW sign boards (lettering abstracted). Render (NW, west end + north side, matching the looking-southeast nomination photo) viewed: long white depot, red hip roof, brackets, sign boards and platform read against the photos.

## Palette / heights

White clapboard walls (clapboard texture), red baked-clay shingle roof, dark green/black window accent, pale trim. Heights estimated from photos/footprint height 4.46 m: eave 3.7 m, hip ridge 6.3 m, chimneys 7.0 m.

## Gaps / unmodelled complex members

Single-building listing; nothing else to model. South elevation (bay position, window rhythm) from Section 7 text only -- no south photo; sign lettering abstracted as blank boards; decorative ridge flashing abstracted. No Mapillary needed; NPS photos plus text were sufficient.

## Judge reviews

# Independent stage-3 judge — 82001832 Medicine Bow Union Pacific Depot

Judge did not sculpt this model. `candidate.gltf` verified byte-identical to
`rounds/stage-3.gltf` (cmp clean; sha256
`dc3b8b7dfb3f8d354041c759c1aa27d1ba7255366317e4402f4d15fc0dc4d93a`).

## Evidence viewed

- Nomination Section 7 in cache `~/workspace/goals/national-nrhp-buildings-map/hidden_files/wyoming-2026-12-30/nps-cache/82001832.txt`
  (Text/Photos PDFs alongside): single-story white clapboard rectangular
  depot (1912, Union Pacific), hip roof with red baked-clay shingles,
  flared eaves on large stylized bracket supports, 1/1 wood windows
  evenly spaced along the sides, chimney from the eastern hip and a
  second from the centre of the decorative flashing ridge, platform on
  the west narrow end, bay window on the south long side for watching
  trains 75-100 ft south, concrete foundation.
- Nomination photos `82001832-sheet.jpg` (west and north faces looking
  southeast; west face looking northeast): deep bracketed eave overhang
  with big curved stylized brackets, MEDICINE BOW roof sign, wide west
  freight door with multi-pane transom, raised timber platform, bright
  white horizontal clapboard.
- `README.md`, `sculpt.py` (named 324.3 m2 footprint, 29.9x10.8 m
  rectangle incl. eave overhang with walls inset ~0.75 m; eave 3.7 m,
  ridge 6.3 m, chimneys 7.0 m; south bay from text only) and
  `render.png` (NW view) against the photos.

## Identity / footprint

Identity: sound. Named "Medicine Bow Museum" candidate, point-in-
footprint, long rectangle consistent with the depot plus flared-eave
overhang; single-building listing, nothing else to model. The south bay
is text-only evidence (no south photo) and is not visible in the render,
so it is taken on the sculptor's documentation, not verified here.

footprintProblem: `none`

## Scores

| Category | Score |
|---|---:|
| Massing/roof | 4.0 |
| Openings/bays | 3.5 |
| Features | 3.0 |
| Materials/color | 3.5 |
| Footprint fit | 4.0 |
| **Mean** | **3.6** |

Verdict: **PASS / publishable** (bar: mean >= 3.5, no category < 3,
footprint >= 3; under ship-everything it ships either way, this one
clears the bar).

## Largest discrepancy

The signature eave treatment is under-modelled: the large stylized
curved brackets of the photos shrink to small red ticks under a thin,
only slightly flared eave, and the MEDICINE BOW sign boards sit blank
and half-sunk into the roof slope rather than standing on the ridge/
eave as lettered boards. Walls also render cream/beige rather than the
bright white clapboard of text and photos, and the west freight door
reads as a dark opening instead of the pale paneled door with transom.

## Fixes, in order

1. Enlarge/deepen the brackets to the photos' stylized curved profile
   and increase eave flare/overhang so the bracketed canopy reads at
   map scale.
2. Raise the sign boards clear of the roof plane and add MEDICINE BOW
   lettering (or a lettered texture) on west and north boards.
3. Whiten the clapboard (visible horizontal coursing), pale paneled
   west freight door with multi-pane transom, timber-toned platform.
4. Verify the south bay position/rhythm against any south-side imagery
   before a future round; it currently rests on Section 7 alone.
