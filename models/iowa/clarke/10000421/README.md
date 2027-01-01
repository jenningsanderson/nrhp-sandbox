---
nrhp_ref: '10000421'
name: Osceola Masonic Block
state: iowa
county: Clarke
city: Osceola
address: 101-103 S. Main St.
gers_id: e203f85a-e348-449a-a519-22dd01b21d8b
status: held
held_reason: independent re-judge stage-5 mean 3.40 below pass bar; see JUDGE.md Re-Judge
lon: -93.76539434
lat: 41.03473386
eave_height_m: 11.6
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000421.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000421.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000421
quality:
  verdict: HELD
  score: 3.40
  mean: 3.40
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3.5, materials_color: 3.5, footprint_fit: 3.0}
  footprint_fit: 3.0
  footprint_problem: too-big
  held_reason: independent re-judge stage-5 mean 3.40 below pass bar; see JUDGE.md Re-Judge
  review_status: "independent re-judge (did not sculpt), 2026-12-31 Iowa W2-6 stage-5; see JUDGE.md Re-Judge"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -93.76539434
  lat: 41.03473386
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture-iowa-w12.json (hidden_files/iowa-2026-12-31)
  footprint_version: 1
  footprint_wkb_hex: 01030000000100000006000000d73ed301ff7057c0890b40a374844440e97bb207ff7057c0ded38b907084444080c05ebcfa7057c091da1f8370844440df27582dfa7057c0d29b9b8070844440cdea7827fa7057c01293269474844440d73ed301ff7057c0890b40a374844440
publishable: false
---

# 10000421 - Osceola Masonic Block

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round, held pending re-judge). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
evidence. No generic generator, no photo textures, regular strip-built
windows (no bowtie/X), wall material carries baseColorFactor. Index/county
README are the coordinator's; not touched here. Status: **HELD — independent judge W2-6 stage-3 mean 3.30; stage-5 fix candidate held pending re-judge**. Text read, figures/photos in text viewed; Photos PDF not digitized (cached .notdigitized); Mapillary not needed. NPS cache-first in iowa-2026-12-31/nps-cache,
sequential paced fetch, no 429.

## Evidence (nomination Section 7 read; photos viewed where digitized)

1872 simplified Italianate three-story stucco-covered brick, 40 ft on Main (west) by 80 ft along Washington (north), limestone foundation/water table, flat roof, west facade two storefronts below two recessed panels of 3 round-arched windows per upper floor, pilasters, patterned frieze, corbelled cornice, central pediment with round-arched panel (compass and square), horseshoe terracotta hoodmolds, star anchor irons, north elevation 5 pilaster panels with window pattern 3-1-2-2-2 east-to-west, arched storefront + upper entry at east end north, east rear doors/fire escape/chimneys. Photos PDF not digitized; figures/photos in nomination text viewed.

## Match decision / footprintProblem

REASSIGNED: index top 5eed6931 Studio 201 (12.6x15.7 m) rejected - wrong orientation/size and index point ~205 m north of the Square. e203f85a named China Star (restaurant in the block), 25.0x14.0 m E-W at NE corner of Square, converges on 80x40 ft (24.4x12.2 m) with width inflated. Coordinator must update index GERS. footprintProblem too-big. footprint_problem: too-big (single INDEX_SCHEMA vocabulary value).

## Stages

1. Massing: footprint-locked volumes, roof forms, porches/bays/cupola as evidenced.
2. Openings/features: doors/windows/bays/dormers at nomination counts, regular rectangles/arches.
3. Materials/refinement: bands/cornices/brackets, coursing/clapboard lines, signs, foundation.
5. Judge fix round (below). Candidate = stage 5, HELD pending independent re-judge.

## Palette / heights

Three stories, flat roof sloping east, corbelled cornice and west pediment to 12.6 m. Wall [0.76, 0.68, 0.58, 1], roof [0.36, 0.34, 0.32, 1], accent [0.2, 0.26, 0.32, 1] (stucco texture). Eave 11.6 m, total 12.6 m (nomination dimensions where given, else photo proportion).

## Gaps

- Storefronts simplified; fire escape simplified.

## Independent judge (W2-6)

Independent judge (did not sculpt), 2026-12-31, stage 3: massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.0, footprint fit 3.0, mean 3.30 — **HELD**, status `held`, footprint_problem `too-big`. Full critique/fixes in `JUDGE.md` (package-only, not committed). Evidence: nomination Text from nps-cache (Section 7 read, figures/photos in text viewed); Photos PDF not digitized.

## Stage 5 fix (2026-12-31, held pending re-judge)

Largest judge discrepancy addressed first: south wall pulled in so the block
is 12.2 m (40 ft) wide within the inflated footprint (north wall kept on
Washington; footprint_problem remains `too-big` for the coordinator/GERS
record), and the six invented, undocumented south party-wall upper windows
removed (south party wall now blank). Terra-cotta differentiation added:
alternating quoin blocks at the west/north corners, patterned frieze blocks
under the corbelled cornice on west/north, and horseshoe hoodmold drops +
keystones on the regular strip-built round-arched windows (no bowtie/X);
stepped central pediment with legible round-arched compass-and-square panel.
Wall material carries baseColorFactor. Not yet re-judged: status remains
**HELD** with the stage-3 independent scores above (mean 3.30,
footprint_problem `too-big`); candidate = stage 5 (`rounds/stage-5.gltf`,
`render.png` re-rendered).

## Independent re-judge (stage 5, 2026-12-31)

Verdict **HELD**, mean 3.40 (massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 3.0); footprint_problem: too-big; status: held; publishable: false. Prior mean 3.30. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Stage-5 fixes verified in sculpt/render: south wall pulled in to 12.2 m (40 ft) within inflated 25.0x14.0 m footprint (north/Washington and west/Main edges true), six invented south party-wall windows removed (south wall blank in render), terra-cotta quoins/patterned frieze blocks/horseshoe hoodmold drops+keystones added, stepped pediment with round-arched compass-and-square panel. Largest discrepancy: mean still below bar — footprint remains too-big (model sits inside oversize polygon with south gap, fp at gate minimum 3.0) and stucco/terra-cotta differentiation is token at render scale; west/north identity faces are not shown in render.png (south/east rear view), so pediment/storefront legibility is code-verified only. Fixes: coordinator GERS/index update for reassigned e203f85a; re-render from west/north photo viewpoints; deepen terra-cotta colour contrast vs stucco. Regression/detail: improved materials (+0.5); arched west 3+3 / north 3-1-2-2-2 rhythm regular, no bowtie/X, pediment stepped slab not spire/statue error. Evidence: nomination Text+Photos from iowa-2026-12-31/nps-cache (10000421 Photos not digitized, text figures viewed), prior JUDGE.md, stage-5 render/candidate (candidate hash = rounds/stage-5.gltf), sculpt.py for unseen elevations. Full review in `JUDGE.md` (Re-Judge section). This supersedes the stage-3 judge scores and held-pending-re-judge note above. No sculpt edits made by re-judge. Index/county README sync is coordinator's.
