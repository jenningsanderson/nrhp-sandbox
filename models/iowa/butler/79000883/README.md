---
nrhp_ref: '79000883'
name: Coldwater Church of the Brethren
state: iowa
county: Butler
city: Greene
address: 100 Block N. High St.
gers_id: 53309c19-9c88-4163-badb-8bff0d868a13
overture_version: 2
status: finished
held_reason: null
footprint_problem: too-big
lon: -92.8089603
lat: 42.89217465
eave_height_m: 7.2
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000883.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000883.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000883
  nomination_digitized: true
quality:
  verdict: PASS
  score: 3.50
  mean: 3.50
  scores: {massing_roof: 4.0, openings_bays: 4.0, features: 3.0, materials_color: 3.5, footprint_fit: 3.0}
  footprint_fit: 3.0
  footprint_problem: too-big
  held_reason: null
  review_status: "independent judge (did not sculpt), 2026-12-31 Iowa W2-3 stage-3; see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -92.8089603
  lat: 42.89217465
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 0103000000010000000500000043644799c33357c098405b183372454054e00962c53357c0c1b398333672454052bd9069c83357c063d17476327245404141cea0c63357c03b5e375b2f72454043644799c33357c098405b1833724540
  bbox: [-92.8091072, 42.8920702, -92.8088134, 42.8922791]
publishable: true
---

# 79000883 - Coldwater Church of the Brethren

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the evidence
photographs. No generic generator, no photo textures. County index not
edited by the sculptor; coordinator folds status in (including any
reassignment noted below). Status: **finished** (independent judge 2026-12-31, mean 3.50, PASS; see JUDGE.md).

## Evidence and match

Nomination Section 7 + Photos viewed (front/side, looking south): 1873 front-gable locally-quarried limestone, rubble side/rear, front stone in regular courses, approx 40x60 ft, sanctuary on high windowed basement, side walls four bays, front symmetrical three bays, broad flat stone lintels, tall upper sash, basement 2/2 sash, centre original door later fitted with sash above a ground-level door cut c.1915, semicircular 1873 date plaque over original door lintel, frame parsonage east (non-contributing, not modelled). Photo: steep gable roof, small brick chimney toward rear, stone quoins/coursing.

Kept top candidate 53309c19: clean rectangle 13.7x19.7 m on NE-SW axis, area 272 m2, height 6.7 m, nearest at 12.4 m; other candidates are irregular house-like polygons south (parsonage/neighbours). Oversize vs 40x60 ft. footprint_problem: too-big.

Footprint: Overture 2026-12-16.0 GERS `53309c19-9c88-4163-badb-8bff0d868a13` v2.
Anchor is the footprint ring vertex-mean (-92.8089603, 42.89217465),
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

held pending judge; footprint 13.7x19.7 m vs nomination 40x60 ft (12.2x18.3 m), modelled at nomination size centred on anchor; front taken as NE short end on the footprint axis; heights photo-estimated.

## Independent judge (2026-12-31, Iowa W2-3)

Mean 3.50 (massing/roof 4.0, openings/bays 4.0, features 3.0, materials/color 3.5, footprint fit 3.0) — **PASS**, status `finished`, publishable: true, footprint_problem: `too-big`. Front-gable limestone church on a high windowed basement reads correctly: four tall side bays over four basement windows, symmetrical three-bay front, ground-level c.1915 door below the sash-fitted original door, small rear chimney and stone texture/colour all match nomination and photos. Largest discrepancy: semicircular 1873 plaque is a rectangular panel, broad flat stone lintels and coursed-front vs rubble-side distinction are only token trim/texture, and the footprint is oversize (13.7x19.7 m vs 40x60 ft) though the model is built at nomination size centred on the anchor. Full critique/fix instructions in `JUDGE.md`.
