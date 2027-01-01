---
nrhp_ref: '75000680'
name: Weaver, James B., House
state: iowa
county: Davis
city: Bloomfield
address: Weaver Park Rd. (U.S. 63)
gers_id: 9260f536-69ec-461f-906f-59674ce5ce03
status: finished
held_reason: null
footprint_problem: none
lon: -92.41263856
lat: 40.75535719
eave_height_m: 7.0
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75000680.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75000680.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75000680
quality:
  verdict: PASS
  score: 3.60
  mean: 3.60
  scores: {massing_roof: 4.0, openings_bays: 3.5, features: 3.5, materials_color: 3.5, footprint_fit: 3.5}
  footprint_fit: 3.5
  footprint_problem: none
  held_reason: null
  review_status: "independent re-judge (did not sculpt/fix), post-finalize candidate, 2027-01-01"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -92.41263856
  lat: 40.75535719
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 010300000001000000090000005f58a3c3681a57c0e16bbe00b16044409add49fa6a1a57c02e652a0eb1604440d599d6016b1a57c0309fac18ae604440cbf78c44681a57c02467bc08ae604440f4763a46681a57c06670ef75ad60444007a348ad661a57c00135b56cad6044404348cca2661a57c0995d9c9db160444036d9f5c1681a57c0529731aab16044405f58a3c3681a57c0e16bbe00b1604440
publishable: true
---

# 75000680 - Weaver, James B., House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script, no stage parameter). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
photos/drawings where digitized. No generic generator, no photo textures.
Index/county README are the coordinator's; not touched here. Status:
**held, pending independent judge** (no judge scores claimed).

## Evidence (nomination Section 7 read; photos/drawings viewed)

c.1865; inverted L-shaped two-storey red brick, single-storey rear ell, both gable-roofed, five interior corbeled brick chimneys, sandstone foundation/partial basement; one-over-one centre-pointed sash on two-storey portion topped by denticulated brick hoodmolds, 10 matched first/second pairs; ell rectangular sash under segmental brick arches; principal entrance south side of east-west main transverse adjacent to north-south transverse, single door + rectangular transom, former two-tier porch removed, canvas awning at nomination; frame sitting-room appendage along south side of ell under extension of ell roof. Photos: east end+south side (pointed-arch pairs, steep gables, tall chimneys), west end with main entrance south and one-storey ell.

## Match decision / footprintProblem

REASSIGNED within candidates: index top 1a681f13 (ML, 2.3 m from NRHP point, 40 m south) rejected; chosen 9260f536 named 'James B. Weaver House' (OSM+ML, 264.3 m2, L-shaped outline matching inverted-L + ell) despite 31.4 m from NRHP point - name+plan converge. Coordinator must update index GERS/version. footprint_problem none for chosen outline; anchor its ring vertex-mean, unverified.

footprint_problem: **none**

## Stages

1. Massing: Inverted-L 2-storey brick, cross gables, 1-storey south ell, pointed sash pairs, 5 chimneys.
2. Openings/features: doors/windows/porches at nomination bay counts and photo rhythm, regular spacing.
3. Materials/refinement: foundation/beltcourse/cornice/brackets/chimneys/quoins as evidenced; palette below. Candidate = stage 3.

## Palette / heights

Wall [0.58, 0.33, 0.25, 1], roof [0.32, 0.3, 0.29, 1], accent [0.16, 0.2, 0.24, 1], texture brick.
Eave 7.0 m, total 10.6 m (documented dimensions where given, else photo proportion).

## Gaps

- Exact ell vs sitting-room split and chimney positions estimated from photos/text (five chimneys modelled); north elevations not photographed, windows regularised; awning token only.
- Independent judge still owed; status held until then.

## Independent Re-Judge — post-finalize candidate

Independent judge (did not sculpt/fix this building), 2027-01-01. Wave-3
finalize found sculpt.py edited after the last judged stage; this re-judge
scores the current candidate only. Candidate verification: candidate.gltf
md5 ea5ebe65fa05dbf56195d4d3ef543459 (rounds/stage-5.gltf) — identical to the last saved rounds stage. render.png was NOT stale (2027-01-01 01:46 UTC, after sculpt.py 01:44 UTC) and was left untouched in-dir; a fresh render of candidate.gltf was made to /tmp only for viewing and matches the in-dir render's geometry.
Evidence: NPS cache searched first in iowa-2026-12-31/nps-cache — 75000680 not cached; fetched Text+Photos PDFs paced/sequential from npgallery.nps.gov (HTTP 200, no 429, never Overpass); Section 7 read (inverted-L two-storey red brick, single-storey rear ell, five corbeled chimneys, 10 matched centre-pointed sash pairs with denticulated hoodmolds) and photo p.1 viewed. README/sculpt.py read. Pass = mean >= 3.5, no
category < 3, footprint fit >= 3.

- massing/roof: 4.0
- openings/bays: 3.5
- features: 3.5
- materials/color: 3.5
- footprint fit: 3.5
- mean: 3.60
- verdict: PASS
- footprint_problem: none

Largest discrepancy: Centre-pointed sash and denticulated brick hoodmolds read weakly (hoodmolds token cream strips; render triangulation shards over glazing not counted as geometry defect); ell/sitting-room junction estimated, north elevations unphotographed.

Regression/detail pass: Candidate stage-5 geometry is identical to independently judged stage 3 (verified: glTF diff is only extras.footprintProblem='none' and mesh name candidate vs stage-3; buffers/accessors unchanged), so no regression is possible from the post-finalize edit. Sash pairs regular/matched, five chimneys, no invented spire/dormer/signage.

Fix next round: Optional polish only: sharpen pointed sash/hoodmolds, verify ell junction and north elevations. Ship everything with quality noted; iterate up
to 10 rounds while improving.
