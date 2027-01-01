---
nrhp_ref: '79000884'
name: Wolf, Charles, House
state: iowa
county: Butler
city: Parkersburg
address: 401 5th St.
gers_id: 0bdab687-7433-4734-8504-128d7f094618
overture_version: 4
status: finished
held_reason: null
footprint_problem: wrong-shape
lon: -92.78824463
lat: 42.57561202
eave_height_m: 8.0
total_height_m: 14.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000884.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000884.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000884
  nomination_digitized: true
quality:
  verdict: PASS
  score: 3.60
  mean: 3.60
  scores: {massing_roof: 4.0, openings_bays: 3.5, features: 4.0, materials_color: 3.5, footprint_fit: 3.0}
  footprint_fit: 3.0
  footprint_problem: wrong-shape
  held_reason: null
  review_status: "independent re-judge (did not sculpt), 2026-12-31 Iowa W2-3 stage-5; see JUDGE.md Re-Judge"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -92.78824463
  lat: 42.57561202
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 0103000000010000000500000065355d4f743257c072dc291dac49454067e5a8ed703257c0c0a78306ac4945406dea97e3703257c089128832af494540369ab745743257c0a6875748af49454065355d4f743257c072dc291dac494540
  bbox: [-92.788349, 42.5755623, -92.7881402, 42.5756617]
publishable: true
---

# 79000884 - Wolf, Charles, House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix, = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the evidence
photographs. No generic generator, no photo textures. County index not
edited by the sculptor; coordinator folds status in (including any
reassignment noted below). Status: **finished** (stage-5 independent re-judge mean 3.60, PASS; independent judge 2026-12-31, mean 3.30, HELD; see JUDGE.md).

## Evidence and match

Nomination Section 7 + Photos viewed (from NE): 1895 large late-Victorian brick-veneer house, irregular plan approx 38x50 ft, slate high hip roof with deck and flared eaves over corbelled brick frieze, full-height semicircular bays north and south, round three-story tower with high conical roof at NE corner, gabled dormers N/S/W with cresting/finials, tall panelled SW chimney, rectilinear windows stone sills/flat brick arches, round-arched tower windows, small gable south porch, present east brick entrance porch with round arches/crested gable (original veranda removed).

Kept top candidate 0bdab687: point-in-footprint, 17.0x10.7 m rectangle, 182 m2 vs nomination approx 15.2x11.6 m / 176 m2; rectangle simplifies tower, semicircular bays and porches. footprint_problem: wrong-shape.

Footprint: Overture 2026-12-16.0 GERS `0bdab687-7433-4734-8504-128d7f094618` v4.
Anchor is the footprint ring vertex-mean (-92.78824463, 42.57561202),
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

held pending re-judge (stage-5); simplified rectangle footprint merges tower/bays/porches, modelled features project to footprint edges; heights photo-estimated; removed veranda/original porches not modelled, present east porch modelled.

## Independent judge (2026-12-31, Iowa W2-3)

Mean 3.30 (massing/roof 4.0, openings/bays 3.0, features 3.5, materials/color 3.5, footprint fit 2.5) — **HELD**, status `held`, publishable: false, footprint_problem: `wrong-shape`. Identity strong: high hip roof with deck, round three-storey NE tower with high conical roof and finial (spire, not statue), full-height semicircular north/south bays, N/S/W dormers, SW chimney, east entrance porch and south porch, red-brown brick/slate colours all present. Largest discrepancy: bay cylinders centred on the wall plane project far beyond the footprint and the documented approx 38 ft overall width, so the plan is too wide; north bay lacks its gable roof with flared eaves/brackets and tower round arches are rectangular panels. Full critique/fix instructions in `JUDGE.md`.

## Stage 5 fix round (2026-12-31, held pending re-judge)

North/south semicircular bays pulled in (centres v=+-3.9, r=1.85, outer v=+-5.75; overall width 11.5 m ~ documented 38 ft, was ~14.3 m) with bay windows moved to the new bay faces and south porch pulled inside the same width; north bay given its gable roof with flared eaves and eave brackets, south bay a cornice ring; tower windows given segmented round-arch heads over regular sash. Tower/dormer/porch composition kept; regular rectangular windows elsewhere; wall baseColorFactor written (stage>=3). Saved `rounds/stage-5.gltf` (= candidate), re-rendered `render.png` and viewed. Status remains **held** pending independent re-judge; quality scores unchanged (mean 3.30); footprint_problem `wrong-shape` (simplified rectangle still merges tower/bays/porches).

## Re-Judge (stage-5, 2026-12-31)

Independent re-judge mean **3.60**, verdict **PASS**, status `finished`, publishable: true, footprint_problem `wrong-shape` (footprint_fit 3.0). Scores massing/openings/features/materials/footprint: 4.0/3.5/4.0/3.5/3.0. See JUDGE.md Re-Judge section.
