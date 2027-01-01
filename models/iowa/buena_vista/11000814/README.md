---
nrhp_ref: '11000814'
name: Danish Lutheran Church
state: iowa
county: Buena Vista
city: Alta
address: 113 W. 4th St.
gers_id: e3ce5a72-4cf3-4ff9-96f7-3fac0c1d6329
status: held
held_reason: "North gable window deleted, glazing darkened, and door transom in Gothic arch surround added, but placement inside the merged 455 m2 L-outline (for a 35x26 ft church + 10x10 ft vestibule) and the merged-outline anchor remain unverified, side Gothic glazing still reads washed-out/triangulated in the render, and the stacked gothic/door/transom forms read messy at the entrance."
footprint_problem: too-big
lon: -95.3048719
lat: 42.6733869
eave_height_m: 3.9
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000814.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000814.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000814
quality:
  verdict: HELD
  mean: 3.10
  scores: {massing_roof: 3.5, openings_bays: 3.0, features: 3.5, materials_color: 3.5, footprint_fit: 2.0}
  footprint_fit: 2.0
  footprint_problem: too-big
  held_reason: "North gable window deleted, glazing darkened, and door transom in Gothic arch surround added, but placement inside the merged 455 m2 L-outline (for a 35x26 ft church + 10x10 ft vestibule) and the merged-outline anchor remain unverified, side Gothic glazing still reads washed-out/triangulated in the render, and the stacked gothic/door/transom forms read messy at the entrance."
  review_status: "independent re-judge (did not sculpt), 2026-12-31 stage-5; see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -95.3048719
  lat: 42.6733869
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture-iowa-w123 extract
  footprint_version: 4
  footprint_wkb_hex: 01030000000100000009000000e7864b3382d357c0e695eb6d3356454015e5d2f885d357c00f43ab9333564540e5773f1386d357c0d12346cf2d564540e68013c083d357c01eef9fb82d564540c30655b483d357c0f9de3a5a305645408fe8f92e80d357c08e70ff36305645409bf2d71a80d357c06283859334564540a0a9d72d82d357c05679a7a734564540e7864b3382d357c0e695eb6d33564540
  bbox: [-95.3050613, 42.6732635, -95.3046799, 42.6734886]
publishable: false
---

# 11000814 - Danish Lutheran Church

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`). No generic generator, no photo
textures. Index/county README are the coordinator's; not touched here.
Status: **held, HELD (independent judge 2026-12-31)**.

## Evidence

1887, 35x26 ft (also stated 24x36 ft), 10x10 ft entrance vestibule/coal storage south, stone foundation, simple wood/weatherboard siding (graying), Gothic colourful glass windows, round window above vestibule, rectangular door with transom in Gothic arch surround, congregation faced north, north facade on north lot line. Photos in nomination Text viewed: steep gable, three tall Gothic side windows, stone foundation, no steeple.

## Match decision

Index match retained but outline 29.9x23.4 m / 455 m2 is far larger than 35x26 ft church + vestibule: merged/too-big. Church placed in west lobe at documented dimensions. **footprintProblem: too-big** (vocab per
`models/INDEX_SCHEMA.md`); sculptor footprint-fit estimate 2.0/5.
Anchor unverified.

## Stages

1. Massing on/against the Overture outline (see `sculpt.py`).
2. Openings/features per evidence above.
3. Materials/refinement: bands/trim, palette wall [0.82, 0.8, 0.74, 1], roof
   [0.38, 0.34, 0.3, 1], accent [0.35, 0.45, 0.5, 1], texture wood. Eave 3.9 m,
   total 7.4 m. Candidate = stage 3, HELD.

## Gaps

Exact position/orientation within merged footprint; vestibule roof form from text/photo only.

## Independent judge (2026-12-31, did not sculpt)

Evidence/gaps: Text digitized with photos embedded (exterior/interior viewed); separate Photos PDF not digitized - labelled. Not text-only. Verdict **HELD**, mean 2.90 (massing/roof 3.5, openings/bays 2.5, features 3.0, materials/color 3.5, footprint fit 2.0); footprint_problem: too-big; status: held; publishable: false. Largest discrepancy: Footprint is a merged 455 m2 L-outline for a 35x26 ft church plus 10x10 ft vestibule, so placement in the west lobe and the merged-outline anchor are unverified; a north gable Gothic window is invented (rear photo shows a blank gable) and the three tall dark Gothic side windows read pale/washed-out in the render. Fixes: Obtain/redraw a church-only footprint and re-anchor on it, delete the north gable window, darken/strengthen Gothic glazing, and add the door transom in its Gothic arch surround. Regression/detail: Side windows regular, three per side as documented; silhouette correct: steep gable, south vestibule with round window, no steeple. Stone foundation present. Full review in `JUDGE.md`. No sculpt edits made by judge; index/county README are the coordinator's.

## Stage 5 (2026-12-31, fix per independent JUDGE.md; held pending re-judge)

Invented north gable Gothic window deleted (rear photo shows a blank north gable); Gothic side glazing darkened (accent 0.12/0.16/0.20, was pale/washed-out); door transom added inside a Gothic arch surround on the south vestibule, round window above retained, three tall Gothic windows per side retained. Merged 455 m2 footprint placement/anchor remain unverified (too-big) — a church-only footprint is still needed. `rounds/stage-5.gltf` saved, `candidate.gltf` = stage 5, `render.png` re-rendered, no-arg `sculpt.py` verified. Status remains **held** pending independent re-judge; scores above are the stage-3 judge scores.
