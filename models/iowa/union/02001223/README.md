---
nrhp_ref: '02001223'
name: Jefferson Elementary School
state: iowa
county: Union
city: Creston
address: 501 North Cherry
gers_id: 9a44313d-0981-4796-ba30-5ef61bf9ea0b
status: held
held_reason: "independent stage-5 re-judge mean 3.40 below pass bar (mean>=3.5, no category<3, footprint>=3); see JUDGE.md"
footprint_problem: none
lon: -94.35640954
lat: 41.06236621
eave_height_m: 8.2
total_height_m: 8.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02001223.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02001223.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02001223
quality:
  verdict: HELD
  mean: 3.40
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3.0, materials_color: 3.5, footprint_fit: 3.5}
  footprint_problem: none
  held_reason: "independent stage-5 re-judge mean 3.40 below pass bar (mean>=3.5, no category<3, footprint>=3); see JUDGE.md"
  review_status: "independent re-judge stage-5 (did not sculpt), 2026-12-31 Iowa W2-1; see JUDGE.md"
  publishable: false
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -94.35640954
  lat: 41.06236621
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 0103000000010000000f000000851d6bebcc9657c0188a856bff874440960ff747ce9657c02ac76471ff874440c693933fce9657c03a3a538d0388444042052c5ed19657c01cf3959b03884440c49e2c6bd19657c0a25f5b3ffd8744404eb3e501d19657c078e0ad3dfd8744406b11ac05d19657c00212a859fb874440a1270a99d09657c0d992fa57fb874440d1c2afa2d09657c0c967c3abf6874440c0d02346cf9657c0b72ae4a5f687444060b1e144cf9657c0875e903ef7874440c6c1a563ce9657c09fa05e3af787444067a26362ce9657c06fd40ad3f7874440fc9584facc9657c05d972bcdf7874440851d6bebcc9657c0188a856bff874440
  bbox: [-94.3565319, 41.0622146, -94.3562573, 41.0626101]
publishable: false
---

# 02001223 - Jefferson Elementary School

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos/text. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Status: **held after independent stage-5 re-judge**.
Nomination Text+Photos PDFs fetched cache-first sequentially paced from NPS
pdfhost (no 429) and read/viewed as noted below.

## Evidence (nomination Section 7 / inventory description read; photos viewed unless labelled)

- 1937 Moderne two-storey school on basement, flat roof, multi-coloured light brown brick, limestone belt-courses/copings forming continuous window lintels/sills, metal 1-over-1 windows with transoms in blocks of five; asymmetrical west front to Cherry St: community-room section + recessed classroom section joined by semi-circular entrance (tripartite door, transoms, flanking narrow windows, perpendicular community-room double door, balcony above with JEFFERSON inscribed south); south facade one-storey semi-circular kindergarten wall plus classroom window blocks; east classrooms + northern mechanical wing separated by large rounded-corner brick chimney with limestone; north mechanical/auditorium stage blank. Photos viewed.

## Match decision

Top candidate 9a44313d accepted: point-in-footprint, score 90, 789.7 m2, 23.0x43.7 m stepped outline consistent with north community/mechanical block plus east classroom block; no additions/outbuildings per nomination. Anchor unverified. **footprint_problem: none**.

## Stages

1. Massing: footprint-rooted volumes and roof form from nomination/photos.
2. Openings/features: regular rectangular window/door openings in evidenced bays (no fan-triangulated window polys), entrances and identity features.
3. Materials/refinement: wall material with baseColorFactor, trim/bands/cornice/foundation, candidate = stage 5, held pending independent re-judge.

## Palette / heights

Eave 8.2 m, total 8.9 m. Wall [0.62, 0.47, 0.34, 1], roof [0.34, 0.33, 0.32, 1].

## Gaps

- pending-judge; stepped footprint matches plan but semi-circular entrance/kindergarten curves and five-window blocks are approximated; anchor unverified
- Silhouette checked against nomination/photos: no invented statue/spire; any tower/sign/chimney modelled only where evidenced above.

## Stage 5 fix round (2026-12-31, held pending re-judge)

Systemic stage-5 fix: regular rectangular windows emitted as single quads (not centroid fan-triangles), sculptor centre set to plan centre so outward offsets point out, openings/bands proud of 1.2 m wall panels, dark accent glazing with trim only as frame border; materials keep explicit baseColorFactor. Regression: bay rhythm/heights otherwise unchanged, no invented statue/spire/signage. Semi-circular west entrance drum door moved onto drum west face with flanking narrow windows; south semi-circular kindergarten drum windows added; regular blocks of five with strengthened continuous limestone sill/lintel bands; JEFFERSON inscription plaque with lettering ticks on south balcony; rounded-corner east chimney (corner cylinders + limestone cap); segmented flat roofs (no pyramidal read). Footprint none, anchor unverified. Saved `rounds/stage-5.gltf` (= candidate), re-rendered `render.png`. Status remains **held** pending independent re-judge; quality scores unchanged (stage-3 judge, see JUDGE.md).

## Re-Judge — stage 5 (independent, 2026-12-31)

HELD, mean 3.40 (massing/roof 3.5, openings/bays 3.5, features 3.0, materials/color 3.5, footprint fit 3.5); footprint_problem: none; publishable: false. Largest discrepancy: Identity details token/misplaced: JEFFERSON inscription not legible as lettering, large rounded-corner east chimney reads as boxy rooftop block, balcony above entrance and south kindergarten drum not legible in render; semi-circular entrance drum and five-window blocks with limestone bands now read. Full review in JUDGE.md (Re-Judge section). Index/county README sync is coordinator's.
