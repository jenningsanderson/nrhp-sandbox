---
nrhp_ref: 78001022
name: "Kakaako Pumping Station"
state: hawaii
county: Honolulu
city: "Honolulu"
address: "653 Ala Moana Blvd."
gers_id: 75c6512d-626b-48ca-b2ae-f1dc1f452750
status: held
held_reason: "footprint includes later SE additions; historic core NW portion inferred"
footprint_problem: too-big
lon: -157.86227177
lat: 21.29960136
eave_height_m: 8.5
total_height_m: 24.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001022.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001022.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001022
materials_status: digitized Text+Photos fetched cache-first and read/viewed
quality:
  verdict: HELD
  mean: 2.90
  scores: {massing_roof: 3, openings_bays: 3, features: 3, materials_color: 3, footprint_fit: 2.5}
  footprint_problem: too-big
  held_reason: "footprint includes later SE additions; historic core NW portion inferred"
  review_status: "independent re-judge after stage-5 fix (rejudge-3.json); see JUDGE.md"
  evidence_label: "photo-reviewed: nomination Text Sec.7 + Photos cache; fresh renders both views"
sculpt: sculpt.py
anchor:
  lon: -157.86227177
  lat: 21.29960136
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000050dfd7ed98bb63c0f9febc5fbb4c3540e73345259abb63c0c8c15bd6b34c354067f0f78b99bb63c04d70a076ae4c3540d980632a98bb63c0baab0d04b74c3540ef7b8ad294bb63c005227a08994c354061c43e0194bb63c0d91a5b199e4c3540adf6555e97bb63c0460c9645bc4c3540a428869a97bb63c023c621d1ba4c3540faa70afc97bb63c0f291393bbe4c35406df882bb98bb63c006e1c09ab94c354050dfd7ed98bb63c0f9febc5fbb4c3540
  bbox: [-157.8625666, 21.2992101, -157.861817, 21.2997777]
publishable: false
---

# 78001022 - Kakaako Pumping Station

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 1,
and lon/lat outline). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
evidence. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Quality verdict HELD, independent re-judge HELD mean 2.90 after stage 5 (prior judge mean 2.30; JUDGE.md).

## Evidence

1900 Industrial Romanesque cut-bluestone pumping station: single-story with central large two-story rectilinear element, large arched bluestone window, curved gable parapet with 1900 date, small octagonal projection with octagonal hip roof right, lower hip-roof element with large arched door left, triple arched windows, rear tower approx 80 ft tapering with scalloped parapet cap, green tile gable/hip roofs. Photos viewed (front looking SW with tower, stone detail/arch, side elevation).

## Match decision

Nearest 75c6512d (1222 m2, 29.5 m SE) chosen by convergence: Ala Moana Blvd frontage at 653, large low stone-industrial footprint vs 936700e1 modern 3274 m2/20 m block south REJECTED oversize; exact-name Immigration footprint west is a different property. Flagged: distance just over 25 m, footprint extends SE with later additions, historic core modelled at NW portion.

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py).
2. Openings/features: documented doors/windows/porch/tower/marquee features.
3. Materials/refinement: trim bands, pilasters/columns/steps, palette.

## Palette / heights

Dark cut bluestone, green tile roofs, pale tower plaster. Eave 8.5 m, total 24.4 m.

## Gaps

Later concrete-block/shed additions not modelled; tower position rear inferred; date stone abstracted. Footprint problem: footprint includes later SE additions; historic core modelled at NW portion, 29.5m from point.

## Stage 5 fix round (independent re-judge HELD mean 2.90)

Prior independent judge: mean 2.30, verdict HELD (full scores/largest discrepancy in `JUDGE.md`, unchanged). Changes addressing the largest discrepancy: Dark bluestone walls, desaturated green tile; curved-gable parapet (stepped arc) + 1900 panel over enlarged central arch; octagon moved right clear of centre; triple arches at both ends; continuously tapering tower with scalloped octagonal cap and gable link; dentil cornice, bullet abutments (total 25.2).

Regression/detail pass: openings kept regular/symmetrical; silhouette details checked against nomination text/photos; no complexity added without evidence. `uv run python sculpt.py` builds `candidate.gltf` (exit 0), saved as `rounds/stage-5.gltf`. No final verdict/score set here — independent re-judge follows.
