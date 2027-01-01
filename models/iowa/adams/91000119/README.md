---
nrhp_ref: '91000119'
name: Adams County Jail
state: iowa
county: Adams
city: Corning
address: 1000 Benton Ave.
gers_id: 170193bd-7dcf-4afa-ab96-13c4ccf705b0
status: held
held_reason: independent re-judge stage-5 mean 3.10; see JUDGE.md Re-Judge
lon: -94.73480505
lat: 40.99203605
eave_height_m: 7.2
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000119.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000119.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000119
quality:
  verdict: HELD
  score: 3.10
  mean: 3.10
  scores: {massing_roof: 3.0, openings_bays: 3.0, features: 3.0, materials_color: 3.5, footprint_fit: 3.0}
  footprint_fit: 3.0
  footprint_problem: too-big
  held_reason: independent re-judge mean 3.10; see JUDGE.md
  review_status: "independent re-judge (did not sculpt/fix), 2026-12-31 stage-5; see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -94.73480505
  lat: 40.99203605
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 01030000000100000005000000e40fabe408af57c05580947dfc7e4440de0abcee08af57c027648cb4f97e4440e047da3205af57c0a4b38295f97e4440e64cc92805af57c0d2cf8a5efc7e4440e40fabe408af57c05580947dfc7e4440
  bbox:
  - -94.7349202
  - 40.9919917
  - -94.7346899
  - 40.9920804
publishable: false
---

# 91000119 - Adams County Jail

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round, held pending re-judge). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **HELD** (independent judge mean 3.10). Nomination
Text+Photos PDFs digitized and read/viewed (cache-first in iowa nps-cache,
sequential fetch, no 429); Mapillary not needed.

## Evidence (nomination Section 7 read; photos viewed)

1877, 35x25 ft (10.7x7.6 m) rectangular, 2 stories+full basement, elongated hipped roof flat crest E-W, west facade left entry+window matched by 2 above, side walls 4 windows x 3 levels vertically aligned, yellowish cut/coursed limestone, S tie-rod bolts between floors, plain sills/lintels, Greek Revival hood molds on facade, 1877 date stone SW south wall, c.1919 porch on coursed concrete-block base, lost raised parapet (not modelled), in-wall + c.1955 brick external flues, rear concrete-block garage + frame addition. Photos: west porch front, south 4-bay side, east white rear addition.

## Match decision / footprintProblem

REASSIGNED: index top candidate 4e02a377 (219.9 m2, L-shape 13.9x22.1 m N-S, score 37.1) rejected - nomination plan is 35x25 ft with long axis E-W (hipped roof runs E-W, west facade 2 bays, side walls 4 bays) plus west porch and east rear addition, total ~19 m E-W x ~8-10 m N-S. Second candidate 170193bd (181.1 m2, 19.4x9.8 m E-W rectangle, score 36.4, 3.6 m from NRHP point) fits that axis/dimension evidence and is modelled. footprintProblem: index GERS must be changed 4e02a377 -> 170193bd by coordinator (index not touched here); footprint width 9.8 m vs 7.6 m main block suggests ML inflation/rear-addition width, split estimated.

## Stages

1. Massing: footprint-locked volumes, roof forms, towers/porches/bays as evidenced.
2. Openings/features: doors/windows/bays/dormers at nomination bay counts.
3. Materials/refinement: bands, coursing/clapboard lines, brackets, sign/date ticks, foundation. Candidate = stage 3, independently judged HELD (see JUDGE.md); stage 5 fix built, held pending re-judge.

## Palette / heights

Yellowish limestone, dark asphalt hip roof, pale concrete-block porch base, white frame rear addition. Eave 7.2 m, total 9.1 m (nomination dimensions where given, else photo proportion).

## Gaps

- Lost raised parapet not modelled (present roof line per nomination); porch/rear-addition split estimated; interior cell cage not modelled.
- Independent judge run 2026-12-31; see quality scores above, not fabricated.

## Independent judge (2026-12-31, did not sculpt)

Scores: massing 3.5, openings 2.5, features 3.0, materials 3.5, footprint fit 3.0; mean 3.10. Verdict HELD. footprint_problem: too-big — Reassigned footprint axis/dimensions converge (19.4x9.8m E-W vs 35x25ft block+porch+rear addition) but width exceeds 7.6m main block; index GERS change still coordinator's. Full critique/fix instructions in `JUDGE.md`: Massing reads as 2-storey limestone block + lower rear garage/frame addition with elongated hip, but roof pitch/crest is heavier than the low flat-crest hip in photos and west c.1919 porch is barely legible at render edge. Largest discrepancy: side windows render as bowtie/X triangles, not regular tall sash in 4-bay x 3-level alignment; rear addition openings likewise distorted and no garage door. Tie-rods/date stone/hood molds not legible. Fix: rebuild all openings as flush regular rectangles with plain sills/lintels, enlarge/clarify west porch on concrete-block base, lower hip to photo pitch, add garage door and white rear-addition contrast.

## Stage 5 fix (2026-12-31, held pending re-judge)

Regular strip-built sash (no bowtie/X) in 4-bay x 3-level side alignment with plain sills/lintels; west porch enlarged/clarified on concrete-block base with columns, rail and steps; main hip lowered to photo pitch with longer flat crest (total 8.7 m); rear addition given white siding lines, regular windows and a wide panelled garage door; tie-rod plates and date stone made legible. Largest judge discrepancy addressed first; regular windows throughout, no bowtie/X openings. Not yet re-judged: status remains **HELD** with the stage-3 independent scores above; candidate = stage 5 (`rounds/stage-5.gltf`, `render.png` re-rendered).

## Re-Judge update (2026-12-31, independent, did not sculpt/fix)

Verdict **HELD**, mean 3.10 (massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 3.0); footprint_problem: too-big; status: held; publishable: false. Prior mean 3.10 (+0.00). Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Largest discrepancy: Openings are now regular 4-bay sash and garage door/rear windows read, but main hip is still a steep pyramid-like mass vs the low elongated flat-crest hip in photos, west porch remains token at the render edge, side sash are oversized merged strips with basement level barely legible, and rear frame addition is too tall/blocky vs the low white addition over garage. Reassigned 19.4x9.8 m outline still wider than 35x25 ft block+porch+addition split. Fixes: Lower/flatten main hip with longer crest, enlarge west porch on concrete-block base into the composition, shrink sash to tall narrow proportions with legible basement level, lower rear addition and differentiate garage level; coordinator GERS change still required. Regression/detail: Improved openings (+0.5, bowtie/X gone, regular rhythm); regressed massing (-0.5, roof/rear-addition bulk). Tie-rod/date-stone detail token; chimneys oversize. Evidence: nomination Text+Photos from iowa nps-cache, prior JUDGE.md, stage-5 render.png/candidate.gltf (candidate hash = rounds/stage-5.gltf). Full review in `JUDGE.md` (Re-Judge section). This supersedes the stage-3 judge scores and held-pending-re-judge note above. No sculpt edits made by re-judge.
