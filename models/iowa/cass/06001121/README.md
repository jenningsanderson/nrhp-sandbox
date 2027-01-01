---
nrhp_ref: '06001121'
name: American Legion Memorial Building
state: iowa
county: Cass
city: Atlantic
address: 201 Poplar St.
gers_id: 730c03d9-98f1-44c5-9dc4-2e8624f9a5bb
status: held
held_reason: "Below bar (mean 3.10, min 2.0, footprint fit 2.0): see JUDGE.md Independent Judge 2026-12-31 Iowa W3-11."
footprint_problem: too-big
lon: -95.01401590
lat: 41.40843070
eave_height_m: 10.8
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06001121.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06001121.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06001121
  nomination_digitized: true
quality:
  verdict: HELD
  score: 3.10
  mean: 3.10
  scores: {massing_roof: 3.0, openings_bays: 3.5, features: 3.5, materials_color: 3.5, footprint_fit: 2.0}
  footprint_fit: 2.0
  footprint_problem: too-big
  held_reason: "Below bar (mean 3.10, min 2.0, footprint fit 2.0): see JUDGE.md Independent Judge 2026-12-31 Iowa W3-11."
  review_status: "independent judge (did not sculpt), 2026-12-31 Iowa W3-11; agent a221a970-7d5a-4421-9398-63227a83cdb4"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -95.01401590
  lat: 41.40843070
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 01030000000100000005000000fa75f1c8e9c057c0f5e0496650b44440a05b9ebde9c057c099d30a783eb44440e699f27ce1c057c0bc4dc9833eb444403fb44588e1c057c0185b087250b44440fa75f1c8e9c057c0f5e0496650b44440
  bbox: [-95.0142691, 41.4081564, -95.0137627, 41.408705]
publishable: false
---

# 06001121 - American Legion Memorial Building

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(+openings/features), `stage-3.gltf` (+materials/refinement, = candidate).
Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with
the evidence photographs. No generic generator (sculpt_lib primitives only),
no photo textures. County index not edited by the sculptor; coordinator
folds status/GERS corrections in.

## Evidence and match

Section 7 read: 1929-30 Atlantic Armory, two-story brick/stone-veneered tile, Modernistic/Art Deco, 103x62 ft exclusive of 1953 vehicle storage 81x29 ft at south side; two-story front head house (entry/stairs/offices), two-story open drill hall bulk, raised central stone pavilion on symmetrical main (east) facade with flanking red-brick wings, broad square engaged columns with stepped concentric-square capitals, stone cornice with inscription and bull/Classical motifs continued along side wings/walls, three two-story entrance bays with fluted engaged columns, doors below windows above, stone spandrels naming WWI battles; drill-hall end walls gable profile, roof vaulted/semicircular, east gable hidden by head house; vehicle storage flat roof, finished east facade, five square windows on sidewall, large garage door west end, concrete-block south/west walls. Photos viewed. Index candidate was a 60 m2 ML fragment; the 2559 m2 rectangle is the whole parcel/block incl. parking, far larger than 103x62+vehicle plan, so building is modelled at its documented size against the rectangle's east/north edges; footprint_problem too-big (placement against those edges is the main uncertainty).

Footprint: Overture 2026-12-16.0 GERS `730c03d9-98f1-44c5-9dc4-2e8624f9a5bb` v2,
2559.3 m2. Anchor is the footprint ring vertex-mean
(-95.01401590, 41.40843070), embedded in `sculpt.py` as FOOTPRINTS
+ WKB. Nomination Text/Photos PDFs fetched cache-first (paced, no 429)
and read/viewed, except as noted above.

## Status

**Held pending independent judge.** No judge scores are claimed; an
independent judge should score massing/roof, openings/bays, features,
materials/color and footprint fit (footprint_problem: too-big) against
the nomination text/photos before any publishable verdict.

## Stage 5 fix round (2026-12-31, held pending re-judge)

Bespoke judge fixes: drill-hall roof is now a low stepped barrel vault
(ridge 10.1 m, below the 10.8 m head house, behind the parapet/cornice)
instead of the prominent steep gable; central pavilion toned from a
cream slab to a brick field with stone edge piers/head band, battle-name
spandrel panels added between entrance doors and windows above, and
bull/Classical cornice motifs suggested as discs. Systemic: regular
rectangular windows emitted as single quads, openings/bands proud of
wall panels, sculptor centre at plan centre. Footprint remains
too-big (2559 m2 parcel rectangle vs documented 103x62 ft + 81x29 ft
plan against east/north edges; placement still unverified), anchor
unverified.
Regression check: three entrance bays, engaged columns/capitals,
industrial sash, vehicle-storage windows/garage door and chimney
unchanged, no statue/spire substitution. Saved `rounds/stage-5.gltf`
(= candidate, hash-verified), re-rendered `render.png` and viewed it.
Status remains **held** pending independent re-judge; quality scores
above are the unchanged stage-3 judge scores (see JUDGE.md).
Index/county README sync is coordinator's.
