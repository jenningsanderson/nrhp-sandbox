---
nrhp_ref: '76000759'
name: Union Church
state: iowa
county: Decatur
city: Davis City
address: Clark at Sycamore St.
gers_id: 1518a327-5b05-43ea-88c5-8020e70b487d
overture_version: 4
status: finished
held_reason: null
footprint_problem: too-big
lon: -93.80611652
lat: 40.63838438
eave_height_m: 7.0
total_height_m: 15.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000759.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000759.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000759
  nomination_digitized: true
quality:
  verdict: PASS
  score: 3.50
  mean: 3.50
  scores: {massing_roof: 4.0, openings_bays: 3.0, features: 4.0, materials_color: 3.5, footprint_fit: 3.0}
  footprint_fit: 3.0
  footprint_problem: too-big
  held_reason: null
  review_status: "independent judge (did not sculpt), 2026-12-31 Iowa W2-3 stage-3; see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -93.80611652
  lat: 40.63838438
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 01030000000100000005000000e14b97b4987357c01e6b4606b951444070d86c9b987357c0eb692c06b4514440f535261f967357c0b0dbb122b45144409b49e537967357c04e1df521b9514440e14b97b4987357c01e6b4606b9514440
  bbox: [-93.8061954, 40.6383064, -93.8060377, 40.6384623]
publishable: true
---

# 76000759 - Union Church

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the evidence
photographs. No generic generator, no photo textures. County index not
edited by the sculptor; coordinator folds status in (including any
reassignment noted below). Status: **finished** (independent judge 2026-12-31, mean 3.50, PASS; see JUDGE.md).

## Evidence and match

Nomination Section 7 + Photos viewed (side from east, front): 1878, 36x56 ft red brick on stone foundation, symmetrical front with slightly protruding central pavilion becoming square clock-and-bell tower at roof line, clock each face, bell atop flat tower roof (outside), front 4/4 sash Romanesque, fanlights over two entrance doors flanking tower, side walls four segmental-arched windows, stone sills, simulated brick cornice/frieze, slanting brick gable parapet, corner pinnacles in photo.

REASSIGNED: top candidate 09a530a7 is 8.2x9.9 m / 77 m2, far too small for 36x56 ft church, and no 11x17 m footprint sits at the index NRHP point. Footprint 1518a327 about 100 m SE is 12.8x16.9 m / 216 m2, N-S long axis, anchor -93.80612,40.63838 matching published coordinates 40.63833,-93.80611 for Clark at Sycamore; side-from-east photo puts tower/front at south end. Width oversize. footprint_problem: too-big.

Footprint: Overture 2026-12-16.0 GERS `1518a327-5b05-43ea-88c5-8020e70b487d` v4.
Anchor is the footprint ring vertex-mean (-93.80611652, 40.63838438),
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

held pending judge; reassigned SE footprint 12.8x16.9 m vs nomination 36x56 ft (11.0x17.1 m), width oversize, modelled at nomination width; Roman arches simplified to regular rectangular openings with trim; bell/clock simplified; heights photo-estimated.

## Independent judge (2026-12-31, Iowa W2-3)

Mean 3.50 (massing/roof 4.0, openings/bays 3.0, features 4.0, materials/color 3.5, footprint fit 3.0) — **PASS**, status `finished`, publishable: true, footprint_problem: `too-big`. Symmetrical red-brick front with slightly protruding central pavilion becoming a square clock-and-bell tower, flat tower roof with external bell, clock faces, two flanking entrance doors, four segmental-arched side windows, simulated brick cornice/frieze, corner pinnacles and stone foundation all read against nomination/photos; reassigned SE footprint matches published Clark/Sycamore coordinates and 36x56 ft length. Largest discrepancy: Romanesque/segmental arches and fanlights are rectangular reads, slanting gable parapet is token pinnacles, roof pitch is shallow vs photos, and footprint width is oversize (12.8 m vs 11.0 m) though modelled at nomination width. Full critique/fix instructions in `JUDGE.md`.
