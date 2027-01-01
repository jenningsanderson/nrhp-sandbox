---
nrhp_ref: '08001283'
name: Chicago, Burlington and Quincy Depot
state: iowa
county: Clarke
city: Osceola
address: 215 N. Main St.
gers_id: 639cd0fe-ba30-4325-ba5f-7ad881892342
status: finished
held_reason: null
lon: -93.7650275
lat: 41.03716665
eave_height_m: 4.6
total_height_m: 6.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08001283.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08001283.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08001283
quality:
  verdict: PASS
  score: 3.70
  mean: 3.70
  scores: {massing_roof: 4.0, openings_bays: 4.0, features: 3.5, materials_color: 3.5, footprint_fit: 3.5}
  footprint_fit: 3.5
  footprint_problem: none
  held_reason: null
  review_status: "independent judge (did not sculpt), 2026-12-31 Iowa W2-6 stage-3; see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -93.7650275
  lat: 41.03716665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture-iowa-w12.json (hidden_files/iowa-2026-12-31)
  footprint_version: 2
  footprint_wkb_hex: 01030000000100000005000000ad9fa3faf37057c05f155e38c6844440b0027cb7f97057c0eb3e5b62c084444087e52a71f87057c01c2b8c88bd844440848252b4f27057c090018f5ec3844440ad9fa3faf37057c05f155e38c6844440
publishable: true
---

# 08001283 - Chicago, Burlington and Quincy Depot

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
evidence. No generic generator, no photo textures, regular strip-built
windows (no bowtie/X), wall material carries baseColorFactor. Index/county
README are the coordinator's; not touched here. Status: **PASS — independent judge W2-6, mean 3.70**. Text read (elevations in text); Photos PDF not digitized (cached .notdigitized); Mapillary not needed. NPS cache-first in iowa-2026-12-31/nps-cache,
sequential paced fetch, no 429.

## Evidence (nomination Section 7 read; photos viewed where digitized)

1907 single-story reddish-brown brick depot approx 113x32 ft, low hip roof broad eaves, limestone water table and two belt courses (sill and transom head), shallow rectangular bay center south and polygonal bay center north each 3x22 ft with shallow hip caps and triple windows, freight/baggage west (high short windows, double doors), waiting room east (triple windows north/south, east door flanked by double windows), transoms over doors and double/triple windows, single chimney over freight area, brick platform three sides. Photos PDF not digitized; text + elevations read.

## Match decision / footprintProblem

REASSIGNED: index top 72aa2b94 (8.4x10.6 m) and all index candidates rejected - index point is ~210 m north of the depot (41.0372,-93.7650, Main & E Clay). 639cd0fe named Osceola Amtrak, 35.4x11.6 m diagonal NE-SW, converges on 113x32 ft plus central bays and track diagonal. Coordinator must update index GERS. footprintProblem none. footprint_problem: none (single INDEX_SCHEMA vocabulary value).

## Stages

1. Massing: footprint-locked volumes, roof forms, porches/bays/cupola as evidenced.
2. Openings/features: doors/windows/bays/dormers at nomination counts, regular rectangles/arches.
3. Materials/refinement: bands/cornices/brackets, coursing/clapboard lines, signs, foundation. Candidate = stage 3, held pending independent judge.

## Palette / heights

One story, low hip roof broad eaves to 6.5 m, central bays both sides. Wall [0.5, 0.27, 0.2, 1], roof [0.32, 0.3, 0.28, 1], accent [0.18, 0.24, 0.3, 1] (brick texture). Eave 4.6 m, total 6.5 m (nomination dimensions where given, else photo proportion).

## Gaps

- No nomination photos; platform simplified.

## Independent judge (W2-6)

Independent judge (did not sculpt), 2026-12-31, stage 3: massing/roof 4.0, openings/bays 4.0, features 3.5, materials/color 3.5, footprint fit 3.5, mean 3.70 — **PASS**, status `finished`, footprint_problem `none`. Full critique/fixes in `JUDGE.md` (package-only, not committed). Evidence: nomination Text from nps-cache (Section 7 + elevations read); Photos PDF not digitized — TEXT-ONLY label retained.
