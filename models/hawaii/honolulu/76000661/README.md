---
nrhp_ref: 76000661
name: "Palama Fire Station"
state: hawaii
county: Honolulu
city: "Honolulu"
address: "879 N. King St."
gers_id: 96349f62-0f5a-4b21-b0d6-1fbc932922ec
status: held
held_reason: "ML roof fragment half documented width; adjacent fragment unclaimed"
footprint_problem: too-small
lon: -157.867893675
lat: 21.323944275000002
eave_height_m: 7.6
total_height_m: 18.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000661.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000661.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000661
materials_status: digitized Text+Photos fetched cache-first and read/viewed
quality:
  verdict: HELD
  mean: 2.80
  scores: {massing_roof: 3, openings_bays: 3, features: 3, materials_color: 3, footprint_fit: 2}
  footprint_problem: too-small
  held_reason: "ML roof fragment half documented width; adjacent fragment unclaimed"
  review_status: "independent re-judge after stage-5 fix (rejudge-3.json); see JUDGE.md"
  evidence_label: "photo-reviewed: nomination Text Sec.7 + Photos cache; fresh renders both views"
sculpt: sculpt.py
anchor:
  lon: -157.867893675
  lat: 21.323944275000002
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b3ba302dc5bb63c0e24a2cdfe9523540c2a15cbfc5bb63c01e2ad725f45235402fbfd364c6bb63c078a92226f25235403c2872d2c5bb63c0664925e1e7523540b3ba302dc5bb63c0e24a2cdfe9523540
  bbox: [-157.867968, 21.3238507, -157.8678194, 21.3240379]
publishable: false
---

# 76000661 - Palama Fire Station

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 4,
and lon/lat outline). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
evidence. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Quality verdict HELD, independent re-judge HELD mean 2.80 after stage 5 (prior judge mean 2.10; JUDGE.md).

## Evidence

1901 English-bond brick fire station, plan 65x45 ft facing North King St, 75-ft brick/stucco hose-drying tower at rear with coupled stilted-arch vents, hip roof (originally tile, now shingled), corbie-stepped gable on forward slope, four basket-arch service doors (two in frontispiece), upper gallery of three arches with balustrade flanked by double-hung windows, Flemish-bond string courses/voussoirs with striped sunburst brickwork in photos. Photos 1-2 viewed (west face from North King, south+west facades).

## Match decision

Top candidate 96349f62 score 38.8 dist 1.2 m chosen, but ML footprint 166 m2 / 18.8x8.8 m is undersize vs documented 65x45 ft (19.8x13.7 m, 272 m2): length matches, width is a roof fragment. Second 6a2c6860 score 34.2 is adjacent fragment; margin small. Flagged ML fragment/undersize; model kept inside footprint width.

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py).
2. Openings/features: documented doors/windows/porch/tower/marquee features.
3. Materials/refinement: trim bands, pilasters/columns/steps, palette.

## Palette / heights

Pale stucco/brick, red-brown brick stripes, dark shingle hip roof. Eave 7.6 m, total 18.0 m.

## Gaps

Width compressed to footprint; striped voussoir sunburst abstracted as accent bands; tower height from text '75' read as feet. Footprint problem: ML roof fragment undersize vs 65x45ft plan; adjacent fragment not claimed.

## Stage 5 fix round (independent re-judge HELD mean 2.80)

Prior independent judge: mean 2.10, verdict HELD (full scores/largest discrepancy in `JUDGE.md`, unchanged). Changes addressing the largest discrepancy: Long King St facade now carries 2 pale paneled service doors, 3-arch gallery with balustrade, flanking double-hung windows; hose tower centred behind ridge; corbie-stepped gable centred on forward slope with louver; brick walls, striped sunburst voussoirs, trim string courses, wide eaves.

Regression/detail pass: openings kept regular/symmetrical; silhouette details checked against nomination text/photos; no complexity added without evidence. `uv run python sculpt.py` builds `candidate.gltf` (exit 0), saved as `rounds/stage-5.gltf`. No final verdict/score set here — independent re-judge follows.
