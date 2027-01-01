---
nrhp_ref: '03000819'
name: Cass County Court House
state: iowa
county: Cass
city: Atlantic
address: 5 W. 7th St.
gers_id: 93d4ff3c-380e-4280-96f0-9485e37131c9
status: held
held_reason: "Below bar (mean 3.30, min 3.0, footprint fit 3.0): see JUDGE.md Independent Judge 2026-12-31 Iowa W3-11."
footprint_problem: too-big
lon: -95.01393764
lat: 41.40353235
eave_height_m: 12.2
total_height_m: 12.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000819.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000819.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000819
  nomination_digitized: true
quality:
  verdict: HELD
  score: 3.30
  mean: 3.30
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3.5, materials_color: 3.0, footprint_fit: 3.0}
  footprint_fit: 3.0
  footprint_problem: too-big
  held_reason: "Below bar (mean 3.30, min 3.0, footprint fit 3.0): see JUDGE.md Independent Judge 2026-12-31 Iowa W3-11."
  review_status: "independent judge (did not sculpt), 2026-12-31 Iowa W3-11; agent a221a970-7d5a-4421-9398-63227a83cdb4"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -95.01393764
  lat: 41.40353235
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 0103000000010000000f000000072d7f19e7c057c0cc41d0d1aab344406a5c493ceac057c0de7eafd7aab344405e3b623eeac057c0e6eb32fca7b3444023dbf97eeac057c07aab09fda7b3444076d95482eac057c09b32816ca3b344405b34aec9e4c057c0a1377062a3b3444091d442c9e4c057c0acf996dea3b34440283394c9dfc057c047be5cd5a3b34440f392ffc9dfc057c01882774da3b34440823c1636dec057c05943f34aa3b3444005bf0d31dec057c05c8c26bca9b34440f3a908dcdfc057c01acbaabea9b34440f3a908dcdfc057c080aac07fa9b34440664cc11ae7c057c0cda32c8da9b34440072d7f19e7c057c0cc41d0d1aab34440
  bbox: [-95.0143133, 41.4034208, -95.0135615, 41.4036512]
publishable: false
---

# 03000819 - Cass County Court House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(+openings/features), `stage-3.gltf` (+materials/refinement, = candidate).
Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with
the evidence photographs. No generic generator (sculpt_lib primitives only),
no photo textures. County index not edited by the sculptor; coordinator
folds status/GERS corrections in.

## Evidence and match

Section 7 read: 1934 PWA Moderne, original 135x70 ft, front north, glazed gray brick, Bedford limestone foundation/cut stone, central section seven bays 3.5 stories ~38-40 ft, original 1.5-story wings at west/east ends half central height, raised basement, stepped brick pilasters, dentiled stone band, cast-bronze lettering, three tall center windows with decorative grills and Art Deco eagle block, rounded stone cornice bands, limestone entrance steps between cut-stone balustrades with Art Deco light standards, bronze/copper doors under transom with grillwork, stepped brickwork, fan-pattern entrance hood; east/west 3-story sections six narrow windows; south nine bays, center entrance canopy; ca.1984 correctional wing at west end ~70x83 ft matching brick, few windows. Photos viewed. Index candidate was a separate west 532 m2 block (garage/parking side); named candidate 'Cass County Courthouse' 1336.6 m2 is the courthouse merged with correctional wing, modelled as original plus lower west wing; footprint_problem too-big.

Footprint: Overture 2026-12-16.0 GERS `93d4ff3c-380e-4280-96f0-9485e37131c9` v2,
1336.6 m2. Anchor is the footprint ring vertex-mean
(-95.01393764, 41.40353235), embedded in `sculpt.py` as FOOTPRINTS
+ WKB. Nomination Text/Photos PDFs fetched cache-first (paced, no 429)
and read/viewed, except as noted above.

## Status

**Held pending independent judge.** No judge scores are claimed; an
independent judge should score massing/roof, openings/bays, features,
materials/color and footprint fit (footprint_problem: too-big) against
the nomination text/photos before any publishable verdict.

## Stage 5 fix round (2026-12-31, held pending re-judge)

Bespoke judge fixes: cast-bronze lettering suggested as dark letter
ticks on the band over the centre bays (not literal text), Art Deco
eagle block with wings/disc added, decorative grills over the three
tall centre windows, dentiled stone band under the north cornice, six
narrow windows on each 3-storey side section above the wing roofs
(east visible in render), glazed gray brick lightened and accent
darkened to bronze/glass so openings read. Systemic: regular
rectangular windows emitted as single quads, openings/bands proud of
wall panels, sculptor centre at plan centre. Footprint remains
too-big label (original + ca.1984 correctional wing together fill the
1336.6 m2 outline), anchor unverified.
Regression check: seven-bay rhythm, half-height wings, entrance
steps/balustrades/light standards/fan hood unchanged, no
statue/spire substitution. Saved `rounds/stage-5.gltf` (= candidate,
hash-verified), re-rendered `render.png` and viewed it. Status
remains **held** pending independent re-judge; quality scores above
are the unchanged stage-3 judge scores (see JUDGE.md). Index/county
README sync is coordinator's.
