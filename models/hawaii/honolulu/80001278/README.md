---
nrhp_ref: 80001278
name: Kalihi Fire Station
state: hawaii
county: Honolulu
city: Honolulu
address: 1742 N. King St.
gers_id: db0135a1-8e89-44e6-80ac-47de1f09532f
overture_version: 4
status: held
held_reason: "independent re-judge HELD mean 3.20 (footprint fit 2.5); ambiguous neighbour, alternative ba2f484e at 13.1 m not excluded"
footprint_problem: unsure-match
lon: -157.8757481
lat: 21.3419923
eave_height_m: 7.2
total_height_m: 18.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001278.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001278.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001278
  materials_status: text+photos fetched cache-first and read/viewed
quality:
  verdict: HELD
  mean: 3.20
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3.0, materials_color: 3.5, footprint_fit: 2.5}
  footprint_problem: unsure-match
  held_reason: "independent re-judge HELD mean 3.20 (footprint fit 2.5); ambiguous neighbour, alternative ba2f484e at 13.1 m not excluded"
  review_status: "independent re-judge after stage-5 fix (rejudge-4.json); see JUDGE.md"
  evidence_label: "photo-reviewed"
sculpt: sculpt.py
anchor:
  lon: -157.8757481
  lat: 21.3419923
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_wkb_hex: 010300000001000000050000006506e05505bc63c05c3eed4b915735407449303006bc63c0cc49833694573540ca3be2eb06bc63c05bb9725188573540bbf8911106bc63c0ebaddc66855735406506e05505bc63c05c3eed4b91573540
  bbox: [-157.8758449, 21.3418793, -157.8756513, 21.3421053]
publishable: false
---

# 80001278 - Kalihi Fire Station

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 4,
and lon/lat outline). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement
= candidate). Rendered `render.png` and compared with nomination evidence.
No generic generator, no photo textures, JUDGE.md present (independent judge, stage 3).
Index/county README are the coordinator's; not touched here.

## Evidence

1924 G.R. Miller Spanish Mission fire station, 1742 N. King St.: two-story cream stucco, red-tile hipped roof with enclosed eaves, ~60 ft hose tower with single long thin louver per side and paired round-arched louvers with iron balconies near top, second-story round-arched central window flanked by three rectangular windows each side with iron balcony, apparatus bay + pedestrian door at grade, jalousie windows. Kitchen-shop at left rear excluded from nomination. Photos: front from south + outbuilding view viewed (Photos PDF pp.1-4).

## Match

Score 30.2 (<34) but nearest footprint 9.8 m (<=25 m) on NW side of N. King St., 22.2x12.0 m rectangle (263 m2) aligned 65 deg with King St., size/form converging with two-story station; next candidate ba2f484e 13.1 m treated as left-rear kitchen-shop/neighbour. Identity not certain among similar King St. rectangles, flagged held.

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py `_massing`).
2. Openings/features: documented doors/windows/porch/tower features (`_openings`).
3. Materials/refinement: bands, brackets/rails/columns, palette (`_materials`).

## Palette / heights

Eave 7.2 m, total 18.3 m. Wall [0.93, 0.88, 0.76, 1], roof [0.62, 0.25, 0.18, 1],
accent [0.2, 0.18, 0.16, 1], texture stucco (colours from nomination text;
photos B/W).

## Gaps

Tower plan position (SW rear) inferred from front-from-south photo; apparatus-bay width and side fenestration approximated; alternative candidate ba2f484e noted in Match. Colour from text (cream stucco/red tile), photos B/W.

## Stage 5 fix round (2026-12-30, pending independent re-judge)

Prior independent judge (JUDGE.md, stage 3): mean 3.10, verdict
HELD. Tower raised to 17.1 m with low pyramidal cap (was steep pyramid from 15.5 m) plus tower-top balustrade; long thin louver per side with jalousie slats, paired arched louvers enlarged with iron balcony slab/rail on front; enclosed-eave band deepened (off 0.17) with brackets and roof overhang 0.6 m, ridge raised; even 3+3 second-story spacing, central arch enlarged with wider iron balcony; roof tile desaturated.

Regression/detail pass: windows regular with fine muntins (no X-muntin or
irregular complexity), silhouette details checked against nomination
Text Section 7 and Photos (cache) before editing. Build verified:
`uv run python sculpt.py` exit 0, writes candidate.gltf; rendered with
pipeline/render_gltf_png.py and viewed; saved as rounds/stage-5.gltf.
No final verdict/score set here — independent re-judge follows.
