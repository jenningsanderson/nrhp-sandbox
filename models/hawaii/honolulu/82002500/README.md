---
nrhp_ref: 82002500
name: Bishop, Bernice P., Museum
state: hawaii
county: Honolulu
city: Honolulu
address: 1355 Kalihi St.
gers_id: 4887ca46-c9fe-46ae-a885-a7745f181fd1
overture_version: 2
status: held
held_reason: "independent re-judge HELD mean 2.70; merged/complex, one-of-several: Hawaiian Hall separate footprint, hall correspondence unverified"
footprint_problem: one-of-several
lon: -157.87044030833334
lat: 21.332838645833334
eave_height_m: 9.5
total_height_m: 21.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002500.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002500.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002500
  materials_status: text+photos fetched cache-first and read/viewed
quality:
  verdict: HELD
  mean: 2.70
  scores: {massing_roof: 3.0, openings_bays: 2.5, features: 2.5, materials_color: 3.0, footprint_fit: 2.5}
  footprint_problem: one-of-several
  held_reason: "independent re-judge HELD mean 2.70; merged/complex, one-of-several: Hawaiian Hall separate footprint, hall correspondence unverified"
  review_status: "independent re-judge after stage-5 fix (rejudge-4.json); see JUDGE.md"
  evidence_label: "photo-reviewed"
sculpt: sculpt.py
anchor:
  lon: -157.87044030833334
  lat: 21.332838645833334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_wkb_hex: 0103000000010000003100000040db6ad6d9bb63c06db53d3036553540ab329de7d9bb63c0d21e8a5d36553540ab329de7d9bb63c061bfcc1c375535408565c7a1d9bb63c0c6e061da37553540eab70abdd9bb63c0a603fe953a55354026ea6058d9bb63c0ac787eac3b5535401171732ad9bb63c0ff93bf7b47553540f5a7435ddabb63c077d0910145553540b722d687dabb63c02bc3b81b44553540076f59cfdabb63c0c68db6854255354066eabf18dbbb63c0c118366f415535405a0ef450dbbb63c06258b4ef40553540575c1c95dbbb63c050919e7d405535408753e6e6dbbb63c0d3b7713040553540c89e9850dcbb63c0f1e489d640553540b99dc772dcbb63c06af981ab3c5535404ed36707dcbb63c0db583fec3b553540ec7717dedbbb63c018ab724639553540bf0177eadbbb63c0258d768137553540e37b35f6dbbb63c061ab5f44365535408d58d5dcdbbb63c00e51e0f835553540cb225ee8dbbb63c0144262163555354057fd5b13dcbb63c028b9c32632553540d1c88c5cdcbb63c0957b26a02e553540fef9111adcbb63c0d1990f632d553540544b8457dcbb63c0ea1560692a553540848da152dbbb63c0a5bdc11726553540a8357282dbbb63c0b2e77cc22355354081c75cbedabb63c0de167662205535400a21318bdabb63c01ee626c5225535405eac5e34dabb63c08ad063ef20553540c35d62d1d9bb63c0171d7f5825553540ff30f8ead9bb63c0526342cc25553540a880c52bdabb63c0a1e128d42e553540ff30f8ead9bb63c046d26ef43155354085c1ebe9d9bb63c0abf303b23255354028999cdad9bb63c028710cb7325535401f6fa8ced9bb63c03fe1ecd6325535401745b4c2d9bb63c0c8c4f70f33553540379a6db8d9bb63c0459e245d33553540d25e33afd9bb63c0747ee59c33553540db711ea9d9bb63c0bcce86fc335535401d339aa6d9bb63c0d99f7a5a34553540b1f270a7d9bb63c021f01bba345535409ab0a2abd9bb63c032b7312c35553540255d8eb2d9bb63c0d30a1d85355535400508d5bcd9bb63c050e449d235553540ff02e6c6d9bb63c0d8c7540b3655354040db6ad6d9bb63c06db53d3036553540
  bbox: [-157.8706602, 21.3325254, -157.8702595, 21.333122]
publishable: false
---

# 82002500 - Bishop, Bernice P., Museum

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 2,
and lon/lat outline). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement
= candidate). Rendered `render.png` and compared with nomination evidence.
No generic generator, no photo textures, JUDGE.md present (independent judge, stage 3).
Index/county README are the coordinator's; not touched here.

## Evidence

Bishop Museum historic complex (1889-1899): quarry-faced grey lava-rock ashlar, Richardsonian Romanesque, one/two/three-story exhibition buildings (Museum/Polynesian/Hawaiian Halls) plus Paki/Konia/Bishop Halls, entrance porch with two large arches on squat sandstone columns, three-story tower with high-pitched pyramidal striated-copper roof, central gabled pediment, hipped copper roofs, paired gabled dormers with round windows on Hawaiian Hall, dentilled heavy rock cornice. Photos: main building entrance + Kahili/Polynesian views viewed (Photos PDF pp.1-4 of 30).

## Match

Score 90.0, NRHP point in footprint 4887ca46 (1609 m2, 49-vertex complex outline); OSM name 'Jabulka Pavilion' does not name the historic halls and Hawaiian Hall is a separate adjoining footprint f689d87b 37.9 m away, so this footprint is accepted as the main exhibition-complex portion only, merged/complex flagged held. Other complex buildings not modelled.

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py `_massing`).
2. Openings/features: documented doors/windows/porch/tower features (`_openings`).
3. Materials/refinement: bands, brackets/rails/columns, palette (`_materials`).

## Palette / heights

Eave 9.5 m, total 21.0 m. Wall [0.36, 0.34, 0.33, 1], roof [0.36, 0.48, 0.44, 1],
accent [0.14, 0.15, 0.16, 1], texture ashlar (colours from nomination text;
photos B/W).

## Gaps

Footprint-to-hall correspondence (Museum/Polynesian vs pavilion) unverified; tower/entrance placement at south end inferred from photos; dormer/window counts approximated; copper patina colour assumed, photos B/W.

## Stage 5 fix round (2026-12-30, pending independent re-judge)

Prior independent judge (JUDGE.md, stage 3): mean 2.40, verdict
HELD. Single warped roof split into distinct hipped copper roofs per hall (west/east/NE wing) with central gabled pediment (trim gable, round window); paired gabled dormers with round windows on front slope; walls darkened to grey lava ashlar [0.23,0.22,0.21] (in facade texture) with ashlar coursing bands and dentilled cornice; entrance porch rebuilt with two large arches (2.7 m) on three squat columns; tower raised to 16.8 m with steep pyramidal cap and finial; regular arched 1st / rectilinear 2nd windows.

Regression/detail pass: windows regular with fine muntins (no X-muntin or
irregular complexity), silhouette details checked against nomination
Text Section 7 and Photos (cache) before editing. Build verified:
`uv run python sculpt.py` exit 0, writes candidate.gltf; rendered with
pipeline/render_gltf_png.py and viewed; saved as rounds/stage-5.gltf.
No final verdict/score set here — independent re-judge follows.
