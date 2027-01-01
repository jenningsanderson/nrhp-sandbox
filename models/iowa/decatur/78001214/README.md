---
nrhp_ref: '78001214'
name: Stearns, C. S., House
state: iowa
county: Decatur
city: Garden Grove
address: Main St.
gers_id: 7ba408e3-4253-4633-901b-9380f342210c
overture_version: 4
status: held
held_reason: "Below judge bar on independent re-judge (mean 3.10 < 3.5) and footprint fit 2.5 < 3: stage-5 stone bay first storey/bell roof, brick chimneys, strapwork/diamond lights and shingle bands added, but main block still boxy/deep-hipped, north bay/porch identity weak from render angle, and merged wrong-shape footprint 20.1x20.6 m far larger than 44x54 ft house; carriage house separate not modelled."
footprint_problem: wrong-shape
lon: -93.60296193
lat: 40.82659461
eave_height_m: 8.4
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001214.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001214.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001214
  nomination_digitized: true
quality:
  verdict: HELD
  score: 3.10
  mean: 3.10
  scores: {massing_roof: 3.0, openings_bays: 3.0, features: 3.5, materials_color: 3.5, footprint_fit: 2.5}
  footprint_fit: 2.5
  footprint_problem: wrong-shape
  held_reason: "Below judge bar on independent re-judge (mean 3.10 < 3.5) and footprint fit 2.5 < 3: stage-5 stone bay first storey/bell roof, brick chimneys, strapwork/diamond lights and shingle bands added, but main block still boxy/deep-hipped, north bay/porch identity weak from render angle, and merged wrong-shape footprint 20.1x20.6 m far larger than 44x54 ft house; carriage house separate not modelled."
  review_status: "independent re-judge (did not sculpt), 2026-12-31 Iowa W2-3 stage-5; see JUDGE.md Re-Judge"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -93.60296193
  lat: 40.82659461
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 0103000000010000000b0000000745f300966657c0cb924ac2cf694440dd9acf14956657c00d54c6bfcf694440b41b2213956657c0182a5a14d1694440d06adcf6986657c03ca41820d1694440e1a7bbfc986657c05c2b908fcc6944405fe34405986657c09dec0b8dcc69444053c25d07986657c01b704c05cb6944407d5e4c8e966657c033b21a01cb694440bf1fc88b966657c0c7c7ddd6cc694440ef022505966657c09d4830d5cc6944400745f300966657c0cb924ac2cf694440
  bbox: [-93.6030876, 40.8265077, -93.6028488, 40.8266945]
publishable: false
---

# 78001214 - Stearns, C. S., House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix, = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the evidence
photographs. No generic generator, no photo textures. County index not
edited by the sculptor; coordinator folds status in (including any
reassignment noted below). Status: **held** (stage-5 independent re-judge mean 3.10, HELD; independent judge 2026-12-31, mean 2.90, HELD; see JUDGE.md).

## Evidence and match

Nomination Section 7 + Photos viewed (front/north and east): c.1885 2.5-story frame Queen Anne on rock-faced stone foundation, 44x54 ft, high hip roof with gabled projections and jerkin-head dormers, very large semicircular north bay with bell-shaped roof and rock-faced stone first story, clapboard/scalloped shingle/patterned slate textures, curved strapwork in large east/west gable ends, north porch broken into two segments by bay, denticular cornice, short Ionic columns on high stone pedestals, small second-story NE recessed porch, 1/1 sash, diamond-light dormer/gable windows, two tall brick chimneys, roof cresting/finials, buff paint with light-brown trim; carriage house SE separate.

Kept top candidate 7ba408e3: point-in-footprint, irregular 20.1x20.6 m / 294 m2 merging house+bay+porch vs 44x54 ft (13.4x16.5 m) main house; candidate to south is the carriage house. footprint_problem: wrong-shape.

Footprint: Overture 2026-12-16.0 GERS `7ba408e3-4253-4633-901b-9380f342210c` v4.
Anchor is the footprint ring vertex-mean (-93.60296193, 40.82659461),
embedded in `sculpt.py` as FOOTPRINTS + WKB. NPS Text/Photos fetched
cache-first, sequentially paced, no 429. Mapillary not needed.
Photos PDF viewed.

## Stages

1. Massing/roof from footprint axis and nomination dimensions.
2. Openings/features: regular rectangular window/door openings (no
   fan-triangulated window polys), tower/bay/porch/dormer features as noted.
3. Materials/refinement: wall baseColorFactor written with texture,
   foundation/cornice/bands/brackets and silhouette finials checked
   (spire/finial vs statue).

## Gaps

held pending re-judge (stage-5); irregular footprint merges main house, north bay/porch and projections (20.1x20.6 m vs 44x54 ft house), carriage house SE is separate and not modelled; strapwork/shingle textures simplified; heights photo-estimated.

## Independent judge (2026-12-31, Iowa W2-3)

Mean 2.90 (massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.0, footprint fit 2.5) — **HELD**, status `held`, publishable: false, footprint_problem: `wrong-shape`. High hip roof with deck, very large semicircular north bay with bell/conical roof, north porch in two segments on columns/pedestals, dormers, two chimneys, buff/light-brown colours and regular 1/1 openings are present. Largest discrepancy: main block reads boxy and deep-hipped with the bay/porch identity weak from most angles, the merged wrong-shape footprint is far larger than the house, and signature Queen Anne surface detail (strapwork gables, scalloped shingles, stone bay first storey, diamond lights) is token or absent; chimneys are the wrong colour. Full critique/fix instructions in `JUDGE.md`.

## Stage 5 fix round (2026-12-31, held pending re-judge)

North bay strengthened: rock-faced stone first storey (trim) with grey-brown coursing bands under frame upper bay, two-cone bell roof with finial; chimneys brick-red accent (was buff wall colour, sash stays dark), stone foundation grey-brown; east/west gable strapwork (horizontal/vertical/stepped diagonal trim) with diamond lights in the gable triangles and N/S dormer gables; scalloped-shingle band breaks at both storey lines. Main block kept at documented 44 ft width with bay/porch depth ~54 ft inside the merged footprint (re-centring further would worsen fit to the merged outline). Regular rectangular 1/1 windows kept; wall baseColorFactor written (stage>=3). Saved `rounds/stage-5.gltf` (= candidate), re-rendered `render.png` and viewed: brick chimneys, shingle bands and dormer diamond read (north bay/porch are on the far side in this view). Status remains **held** pending independent re-judge; quality scores unchanged (mean 2.90); footprint_problem `wrong-shape`.

## Re-Judge (stage-5, 2026-12-31)

Independent re-judge mean **3.10**, verdict **HELD**, status `held`, publishable: false, footprint_problem `wrong-shape` (footprint_fit 2.5). Scores massing/openings/features/materials/footprint: 3.0/3.0/3.5/3.5/2.5. See JUDGE.md Re-Judge section.
