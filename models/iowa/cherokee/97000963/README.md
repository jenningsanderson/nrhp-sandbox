---
nrhp_ref: '97000963'
name: Lewis Hotel
state: iowa
county: Cherokee
city: Cherokee
address: 231 W. Main St.
gers_id: 1a6166a4-7d77-4d60-b952-76118b473c06
status: finished
held_reason: null
lon: -95.5529322
lat: 42.74945953
eave_height_m: 12.2
total_height_m: 12.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000963.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000963.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000963
quality:
  verdict: PASS
  score: 3.60
  mean: 3.60
  scores: {massing_roof: 4.0, openings_bays: 3.5, features: 3.5, materials_color: 3.0, footprint_fit: 4.0}
  footprint_fit: 4.0
  footprint_problem: none
  held_reason: null
  review_status: "independent judge (did not sculpt), 2026-12-31 Iowa W2-6 stage-3; see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -95.5529322
  lat: 42.74945953
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture-iowa-w12.json (hidden_files/iowa-2026-12-31)
  footprint_version: 1
  footprint_wkb_hex: 0103000000010000000b00000049980e4265e357c09fc5f76aec5f4540140f835465e357c0bea25bafe95f4540ac144c465fe357c01d4f7056e95f454011f461075fe357c0722e6a9cf25f4540d36de41563e357c0b950f9d7f25f454032a42f2963e357c03836960bf05f45400234000a64e357c0f06f2b18f05f454032cfa51364e357c0805e5dbaee5f45402033068c64e357c0275b13c1ee5f4540f6ca619c64e357c03a8abd61ec5f454049980e4265e357c09fc5f76aec5f4540
publishable: true
---

# 97000963 - Lewis Hotel

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
evidence. No generic generator, no photo textures, regular strip-built
windows (no bowtie/X), wall material carries baseColorFactor. Index/county
README are the coordinator's; not touched here. Status: **PASS — independent judge W2-6, mean 3.60**. Text+Photos digitized and read/viewed; Mapillary not needed. NPS cache-first in iowa-2026-12-31/nps-cache,
sequential paced fetch, no 429.

## Evidence (nomination Section 7 read; photos viewed where digitized)

1898 three-story hotel, irregular trapezoidal plan, west facade stepping back in jogs, limestone lower story with quoins and projecting cornice, light brick upper stories with dark-red brick quoin-like corners/diamonds/Xs, wide wooden bracketed cornice, paired/tripled windows with limestone lintels, stone entrance hoods north (Main) and west (Fourth, stained glass The Lewis), east-third commercial storefront, SW dining/commercial entrance.

## Match decision / footprintProblem

Index GERS 1a6166a4 confirmed: Overture name Lewis Hotel, point-in-footprint, stepped west outline matches nomination plan exactly. footprintProblem none. footprint_problem: none (single INDEX_SCHEMA vocabulary value).

## Stages

1. Massing: footprint-locked volumes, roof forms, porches/bays/cupola as evidenced.
2. Openings/features: doors/windows/bays/dormers at nomination counts, regular rectangles/arches.
3. Materials/refinement: bands/cornices/brackets, coursing/clapboard lines, signs, foundation. Candidate = stage 3, held pending independent judge.

## Palette / heights

Three stories: limestone ground floor, two light-brick upper floors, wide bracketed cornice to 12.9 m. Wall [0.72, 0.55, 0.42, 1], roof [0.3, 0.27, 0.25, 1], accent [0.42, 0.16, 0.13, 1] (brick texture). Eave 12.2 m, total 12.9 m (nomination dimensions where given, else photo proportion).

## Gaps

- Bay rhythm approximated; modern shortened windows modelled tall.

## Independent judge (W2-6)

Independent judge (did not sculpt), 2026-12-31, stage 3: massing/roof 4.0, openings/bays 3.5, features 3.5, materials/color 3.0, footprint fit 4.0, mean 3.60 — **PASS**, status `finished`, footprint_problem `none`. Full critique/fixes in `JUDGE.md` (package-only, not committed). Evidence: nomination Text+Photos from nps-cache (Section 7 read, photos viewed).
