---
nrhp_ref: 100004290
name: Ala Wai Villas
state: hawaii
county: Honolulu
city: Honolulu
address: 2455 Ala Wai Blvd.
gers_id: 75147ab7-828a-40da-ad4b-22e2a9086d57
status: held
held_reason: "only one of three contributing buildings modelled (Buildings 2 and 3/carport have no defensible footprint here); identity among Buildings 1/2 unverified"
footprint_problem: one-of-several
lon: -157.82136350000002
lat: 21.2775934
eave_height_m: 6.2
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004290.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004290.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004290
  materials_status: digitized-text+photos-viewed
quality:
  verdict: HELD
  mean: 3.10
  scores: {massing_roof: 3.0, openings_bays: 3.5, features: 3.0, materials_color: 3.5, footprint_fit: 2.5}
  footprint_problem: one-of-several
  held_reason: "only one of three contributing buildings modelled (Buildings 2 and 3/carport have no defensible footprint here); identity among Buildings 1/2 unverified"
  review_status: "independent re-judge after stage-5 fix (rejudge-1.json); see JUDGE.md"
  evidence_label: "digitized-text+photo-log (embedded photos not re-rendered: PDF render timeout)"
sculpt: sculpt.py
anchor:
  lon: -157.82136350000002
  lat: 21.2775934
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002cc2a8ff47ba63c0ce7234a20f473540e1d39cbc48ba63c007d561e01447354007e68d3849ba63c0f1b8a8161147354052d4997b48ba63c0b8567bd80b4735402cc2a8ff47ba63c0ce7234a20f473540
  bbox: [-157.8214381, 21.2775245, -157.8212889, 21.2776623]
publishable: false
---

# 100004290 - Ala Wai Villas

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 2,
and lon/lat outline). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement
= candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`)
and compared with nomination evidence. No generic generator, no photo
textures. Index/county README are the coordinator's; not touched here.
Quality verdict HELD at stage 3 (prior mean 2.80); stage-5 fix pending independent re-judge.

## Evidence

Three Mediterranean/Italianate Revival structures; Buildings 1-2 two-story wood-frame stucco, 44x26 ft, low-pitch clay-tile hipped roof wide boxed overhangs, symmetrical front, open balconies wrought-iron railings, multi-lite casements, entry doors far left/right ground floor, two balconies above, centered casements both levels. Photo p.56 viewed (front, red tile, cream stucco, balcony). Building 3/carport not modelled.

## Match decision

REJECTED top 0e75fe57 (92m2, 10.9m long, unnamed) - shorter than nomination 44ft/13.4m. Chosen 75147ab7 named 'Ala Wai Villas', 114m2, 13.0x8.8m matching 44x26ft, 2 floors, hipped, 12.2m from point (assumptive nearest-by-name/size). Fairway Manor d0a458ca rejected as different named building. Complex: other two contributing buildings not modelled.

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py).
2. Openings/features: documented doors/windows/lanai/tower features.
3. Materials/refinement: trim bands, posts/rails/steps, palette.
4. Independent judge gate: HELD, mean 2.80 (pass bar mean>=3.5, none<3, footprint>=3). Largest discrepancy: Steep saturated-red hip and token balconies, with Buildings 2-3 missing, replace the low-pitch tile-roofed symmetrical villa group. Full scores/fix instructions in JUDGE.md.
5. Fix round (stage-5, addressing the judge's largest discrepancy): Roof lowered to a low-pitch hip (total 8.0 -> 7.3 m) with wide boxed eave fascia and desaturated clay tile; balconies enlarged with full wrought-iron railings (front and sides), brackets and multi-lite double doors; centred casements corrected to two per level with regular multi-lite grids and protruding sills; side external stair with iron handrail to the rounded-arch entry added; rear jalousies modelled with horizontal slats. Buildings 2 and 3/carport still absent for lack of a defensible footprint. Regression/detail pass: window/opening grids kept regular, silhouette details checked against nomination text/photos, no complexity added without evidence. No new verdict or score set here; independent re-judge follows.

## Palette / heights

Wall [0.93, 0.89, 0.8, 1], roof [0.62, 0.28, 0.18, 1], accent [0.12, 0.14, 0.13, 1], texture
stucco. Eave 6.2 m, total 8.0 m.

## Gaps

complex: 1 of 3 contributing buildings modelled; identity of chosen footprint among Buildings 1/2 unverified. Footprint problem: complex-partial.
