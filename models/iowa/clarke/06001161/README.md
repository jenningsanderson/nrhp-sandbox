---
nrhp_ref: '06001161'
name: Cowles House
state: iowa
county: Clarke
city: Osceola
address: 229 W. Cass St.
gers_id: ebc65fff-130b-4f44-a96f-97c63ccd63cc
status: finished
held_reason: null
lon: -93.7691191125
lat: 41.0323754
eave_height_m: 7.6
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06001161.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06001161.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06001161
quality:
  verdict: PASS
  score: 3.50
  mean: 3.50
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3.5, materials_color: 3.5, footprint_fit: 3.5}
  footprint_fit: 3.5
  footprint_problem: none
  held_reason: null
  review_status: "independent re-judge (did not sculpt), 2026-12-31 Iowa W2-6 stage-5; see JUDGE.md Re-Judge"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -93.7691191125
  lat: 41.0323754
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture-iowa-w12.json (hidden_files/iowa-2026-12-31)
  footprint_version: 2
  footprint_wkb_hex: 010300000001000000090000001219b1aa397157c047a753c323844440897ac1a7397157c08fa1084e228444406d6aea86377157c0f4dc4257228444406765fb90377157c04bb43fab278444405f121db8397157c0e67805a2278444400c14c2b4397157c0d5e539c7258444408904f8133a7157c0ab668cc525844440a146c60f3a7157c01d28a6c1238444401219b1aa397157c047a753c323844440
publishable: true
---

# 06001161 - Cowles House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round, held pending re-judge). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
evidence. No generic generator, no photo textures, regular strip-built
windows (no bowtie/X), wall material carries baseColorFactor. Index/county
README are the coordinator's; not touched here. Status: **HELD — independent judge W2-6 stage-3 mean 3.30; stage-5 fix candidate held pending re-judge**. Text+Photos digitized and read/viewed; Mapillary not needed. NPS cache-first in iowa-2026-12-31/nps-cache,
sequential paced fetch, no 429.

## Evidence (nomination Section 7 read; photos viewed where digitized)

ca.1875 high-style Italianate, approx 46x62 ft two-story rosy-red brick, low hip roof, center cupola, gabled dormers east/west/south, shallow projecting wings east/west/north, south facade asymmetrical: double-door entry right under original porch (paired chamfered posts, scroll frieze, iron cresting), polygonal one-story bay left; rectangular bay on west wing; tall slender 2/2 windows, massive sheet-metal hoodmolds, heavy bracketed cornice, stone sills/water table, two brick chimneys with pots, blank hoodmold windows on east stair wall.

## Match decision / footprintProblem

REASSIGNED: index top e89cbf58 (11.6x9.5 m, 107 m2) rejected - far smaller than 46x62 ft (14.0x18.9 m) nomination plan and north of Cass; index point is ~180 m north of the house. ebc65fff (13.1x18.1 m, 211 m2, west bay notch) at 41.0325,-93.76917 converges on dimensions, south facade to Cass, NE corner of Cass/Jackson. Coordinator must update index GERS. footprintProblem none. footprint_problem: none (single INDEX_SCHEMA vocabulary value).

## Stages

1. Massing: footprint-locked volumes, roof forms, porches/bays/cupola as evidenced.
2. Openings/features: doors/windows/bays/dormers at nomination counts, regular rectangles/arches.
3. Materials/refinement: bands/cornices/brackets, coursing/clapboard lines, signs, foundation.
5. Judge fix round (below). Candidate = stage 5, HELD pending independent re-judge.

## Palette / heights

Two stories, low hip roof with cupola to 11.4 m, gabled dormers E/W/S. Wall [0.58, 0.28, 0.22, 1], roof [0.3, 0.29, 0.28, 1], accent [0.17, 0.22, 0.28, 1] (brick texture). Eave 7.6 m, total 11.4 m (nomination dimensions where given, else photo proportion).

## Gaps

- Hoodmold ornament simplified; cupola/porch detail simplified at render scale.

## Independent judge (W2-6)

Independent judge (did not sculpt), 2026-12-31, stage 3: massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 3.5, mean 3.30 — **HELD**, status `held`, footprint_problem `none`. Full critique/fixes in `JUDGE.md` (package-only, not committed). Evidence: nomination Text+Photos from nps-cache (Section 7 read, photos viewed).

## Stage 5 fix (2026-12-31, held pending re-judge)

Largest judge discrepancy addressed first: blank brick cupola box rebuilt as a
windowed drum (arched cupola windows on all four faces, corner pilasters,
cornice band, pyramid cap and finial); tall sash changed from arched openings
to regular strip-built tall rectangular 2/2 windows (no bowtie/X) with
projecting sheet-metal hoodmold caps and stone sills, including the blank east
stair windows; shallow east/north projecting wings massed as volumes with roof
caps (were wall panels); porch given paired posts with bases, scroll-frieze
band/blocks and iron cresting rail/balusters. Wall material carries
baseColorFactor. Not yet re-judged: status remains **HELD** with the stage-3
independent scores above (mean 3.30, footprint_problem `none`); candidate =
stage 5 (`rounds/stage-5.gltf`, `render.png` re-rendered).

## Independent re-judge (stage 5, 2026-12-31)

Verdict **PASS**, mean 3.50 (massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 3.5); footprint_problem: none; status: finished; publishable: true. Prior mean 3.30. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Borderline pass: stage-5 fixes verified — windowed cupola drum (arched windows all four faces, corner pilasters, cornice, pyramid cap/finial) replaces blank box, tall rectangular 2/2 sash with projecting sheet-metal hoodmold caps/stone sills incl. blank east stair windows, east/north shallow wings massed as volumes, porch paired posts/bases, scroll-frieze band/blocks and iron cresting. Two-story rosy-red brick, low hip, south polygonal bay left/entry right, west rectangular bay, dormers E/W/S, two chimneys, bracketed cornice match nomination/photos; reassigned footprint 13.1x18.1 m vs 46x62 ft. Remaining limits: cupola/dormers small and partly occluded in render (south dormer reads as slit), hoodmold shape simplified vs arched sheet-metal hoods in photo, porch dark/low vs tall paired columns in photo. Fixes (optional): enlarge dormer cheeks/cupola drum, arch hoodmold caps, lighten porch. Regression/detail: improved openings/features (+0.5 each); windows regular strip-built, no bowtie/X, no invented tower/spire. Evidence: nomination Text+Photos from iowa-2026-12-31/nps-cache, prior JUDGE.md, stage-5 render/candidate (candidate hash = rounds/stage-5.gltf), sculpt.py for unseen elevations. Full review in `JUDGE.md` (Re-Judge section). This supersedes the stage-3 judge scores and held-pending-re-judge note above. No sculpt edits made by re-judge. Index/county README sync is coordinator's.
