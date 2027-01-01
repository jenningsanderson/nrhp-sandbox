---
nrhp_ref: '02001248'
name: Atlantic High School
state: iowa
county: Cass
city: Atlantic
address: 1100 Linn St.
gers_id: 01d38734-de1c-4783-af8d-abab59db955c
status: held
held_reason: "Below bar (mean 2.90, min 2.0, footprint fit 2.0): see JUDGE.md Independent Judge 2026-12-31 Iowa W3-11."
footprint_problem: too-big
lon: -95.00663296
lat: 41.39933390
eave_height_m: 13.0
total_height_m: 13.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02001248.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02001248.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02001248
  nomination_digitized: true
quality:
  verdict: HELD
  score: 2.90
  mean: 2.90
  scores: {massing_roof: 3.0, openings_bays: 3.0, features: 3.0, materials_color: 3.5, footprint_fit: 2.0}
  footprint_fit: 2.0
  footprint_problem: too-big
  held_reason: "Below bar (mean 2.90, min 2.0, footprint fit 2.0): see JUDGE.md Independent Judge 2026-12-31 Iowa W3-11."
  review_status: "independent judge (did not sculpt), 2026-12-31 Iowa W3-11; agent a221a970-7d5a-4421-9398-63227a83cdb4"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -95.00663296
  lat: 41.39933390
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 010300000001000000290000004761cdb774c057c0ed89647e24b34440f9a9e0a675c057c06a076d8324b344407c43e1b375c057c07999bc5c1fb3444029006b7a75c057c04f1a0f5b1fb344401df68c8e75c057c0121b875517b34440713f3b3b74c057c0d65efa4d17b34440dc7f643a74c057c0eefcec9117b344402a65636f73c057c09bfe918e17b34440bf243a7073c057c07728af3a17b3444078616bb672c057c0242a543717b34440194229b572c057c0351f7ccd17b34440d844662e70c057c012a5bdc117b344403864a82f70c057c02a2f432d17b34440b5fb55806fc057c06bf0be2a17b3444008e3a7716fc057c0fc1bb4571fb34440684aa1e26ec057c03ddd2f551fb34440fd0978e36ec057c061cdb7f41eb344404c4002356bc057c014d44be71eb3444082e096346bc057c037aa2e3b1fb34440e15e99b76ac057c00e2b81391fb34440cf38c3c36ac057c07728af3a17b34440f0c2d66c65c057c0adb13a2817b34440971e4df564c057c01e6d1cb116b34440158b845b63c057c06c38769a16b344404afd063763c057c0b35a05d616b344401b65fd6662c057c036ddfcd016b34440fd06376362c057c05f56725f18b34440b65a71bb61c057c07798405b18b3444063450da661c057c0d1c4e00621b34440daa61da361c057c02a38bc2022b3444003efe4d363c057c04eb27a2c22b344405cf22ecd63c057c035da05de24b3444014b35e0c65c057c0dbd6bbe424b344403d320c0e65c057c0c4ae923424b34440cb6d56d867c057c03b27ac4324b344403234434f6fc057c04d929d6d24b34440d7c5c8ed72c057c04188bf8124b34440ad461bec72c057c08834852925b34440cbe660ec73c057c005b28d2e25b344405382b4b574c057c0822f963325b344404761cdb774c057c0ed89647e24b34440
  bbox: [-95.007184, 41.3991273, -95.0059593, 41.3995728]
publishable: false
---

# 02001248 - Atlantic High School

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(+openings/features), `stage-3.gltf` (+materials/refinement, = candidate).
Rendered to `render.png` (isometric, same projection as
`pipeline/render_gltf_png.py`) and compared with the evidence photographs.
No generic generator (sculpt_lib primitives only), no photo textures.
County index not edited by the sculptor; coordinator folds status in.

## Evidence and match

Section 7 read: 1937 Keffer & Jones Moderne, U-shaped, no additions to historic school; three-story classroom central block, tall one-story gymnasium wing, two-story junior-high/auditorium wing; light brown brick common bond, limestone belt-courses/coping/entrance facades, continuous limestone sills/lintels, symmetrical north front with projecting entrances (main at right/east, stone surround, vertical panels, chevrons to coping, inscribed plaque), groups of four windows between entrances separated by brick pilasters; south facade forms U with auditorium/gym entrances. 1965 junior high east is non-contributing. Photos viewed. Overture footprint 3823 m2 merges historic U with 1965 east building, so model is historic U only within west/central outline; footprint_problem too-big.

Footprint: Overture 2026-12-16.0 GERS `01d38734-de1c-4783-af8d-abab59db955c` v2, 3823.1 m2. Anchor is
the footprint ring vertex-mean (-95.00663296, 41.39933390), embedded in `sculpt.py` as
FOOTPRINTS + WKB. Nomination Text/Photos PDFs fetched cache-first (paced,
no 429) and read/viewed.

## Status

**Held pending independent judge.** No judge scores are claimed; an
independent judge should score massing/roof, openings/bays, features,
materials/color and footprint fit (footprint_problem: too-big) against
the nomination text/photos before any publishable verdict.

## Stage 5 fix round (2026-12-31, held pending re-judge)

Bespoke judge fixes: gymnasium now gable-roofed (ridge N-S) behind a
horizontal brick false front with limestone coping on the south facade,
three sets of double doors separated by stone-capped pilasters with
balcony windows above (was flat roof, one door, four slits); U-court
inner elevations given regular windows. Systemic: regular rectangular
windows emitted as single quads (not centroid fans the painter renderer
overdrew as shards), openings/bands proud of wall panels, sculptor
centre at plan centre. Footprint remains too-big (3823 m2 merged with
non-contributing 1965 east junior high; historic U only, placement
inside outline still unverified), anchor unverified.
Regression check: north groups-of-four/pilasters/entrances and belt
courses unchanged, no statue/spire substitution, windows regular in
re-render. Saved `rounds/stage-5.gltf` (= candidate, hash-verified),
re-rendered `render.png` and viewed it. Status remains **held**
pending independent re-judge; quality scores above are the unchanged
stage-3 judge scores (see JUDGE.md). Index/county README sync is
coordinator's.
