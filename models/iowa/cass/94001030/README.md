---
nrhp_ref: '94001030'
name: McWaid, Job A. and Rebecca E., House
state: iowa
county: Cass
city: Atlantic
address: 702 E. 4th St.
gers_id: d2be8579-de95-4c63-8ded-25c985df6490
status: held
held_reason: "Below bar (mean 3.20): empire/mansard roof still reads as overlapping grey slabs, dormer gables/bullseyes small and barely legible; footprint is main block only, porch/bays/portico beyond outline."
footprint_problem: too-small
lon: -95.00167875
lat: 41.40675175
eave_height_m: 7.0
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001030.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001030.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001030
quality:
  verdict: HELD
  score: 3.20
  mean: 3.20
  scores: {massing_roof: 3.0, openings_bays: 3.5, features: 3.0, materials_color: 3.5, footprint_fit: 3.0}
  footprint_fit: 3.0
  footprint_problem: too-small
  held_reason: "Below bar (mean 3.20): empire/mansard roof still reads as overlapping grey slabs, dormer gables/bullseyes small and barely legible; footprint is main block only, porch/bays/portico beyond outline."
  review_status: "independent re-judge stage-5 (did not sculpt), 2026-12-31 Iowa W3-12; agent ce4e0cf6-c0e8-48e8-ab68-aa1b0f7e6745"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -95.00167875
  lat: 41.40675175
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 01030000000100000005000000bdf9b2591ac057c0207fc40a12b444401b1021ae1cc057c0bb438a0112b44440d432ada81cc057c01c5833d70eb44440761c3f541ac057c081936de00eb44440bdf9b2591ac057c0207fc40a12b44440
publishable: false
---

# 94001030 - McWaid, Job A. and Rebecca E., House

Bespoke sculpt.py (no arguments, writes candidate.gltf beside itself; clean
final script). Rounds: rounds/stage-1.gltf (massing), stage-2.gltf
(+openings/features), stage-3.gltf (+materials/refinement = candidate).
render.png via pipeline/render_gltf_png.py, compared with nomination photos.
No generic generator, no photo textures. Mapillary not needed (NPS photos
sufficient). Status: **held**, verdict **HELD** (independent judge, did not sculpt, 2026-12-31 Iowa W3-12). Held_reason: Below bar (mean 3.00): empire/mansard roof muddled with flat top, gable lattice/bullseye windows absent, enclosed south/west porch shown open, windows render as X-shards; footprint is main block only.

## Evidence (nomination Section 7 read; photos viewed)

Queen Anne, 2.5-storey wood balloon-frame on solid brick foundation, horizontal wood siding, wrap-around open porch (south/west later enclosed), guest drive-through portico with Victorian lattice trim, projecting bay windows first+second floor, empire-style (mansard) roof with gables each direction, lattice-trimmed gables with bullseye windows lighting upper storey, formerly widow's walk/cresting removed. Photos Aug 1991: south+west with enclosed porch small windows, south porch/bay/gables, north+east with side canopy/portico.

## Match decision

Top candidate d2be8579 127.6 m2 plain 12.0x10.8 m rectangle = main block only; porch, bays and portico fall outside ML outline, modelled beyond it. Candidate score 34.2, dist 5.8 m, area
127.6 m2. footprint_problem: **too-small**. Anchor unverified.

## Stages

1. Massing per evidence above.
2. Openings/features per evidence above.
3. Materials/refinement: foundation/cornice/trim bands, palette wall
[0.92, 0.9, 0.85, 1], roof [0.42, 0.42, 0.45, 1], accent [0.5, 0.38, 0.28, 1], texture clapboard.
Eave 7.0 m, total 10.4 m (photo proportion).

## Gaps

Porch/bay/portico extents estimated from photos (outside footprint); widow's walk omitted (removed); lattice trim simplified.

## Stage 5 fix round (2026-12-31, held pending re-judge)

Systemic stage-5 fix: regular rectangular windows emitted as single quads
(not centroid fan-triangles that the painter-sorted renderer overdrew as
irregular shards -- the judge's regular-window regression), sculptor centre
set to plan centre so outward offsets point out, openings/bands proud of
1.2 m wall panels, dark accent glazing with trim only as frame border.
Bespoke judge fixes: Clean two-tier empire/mansard roof with small deck (was overlapping slabs/flat top; widow's walk removed, not rebuilt), dormer gables in all four directions (north added) each with bullseye disc and lattice-trim frame, south/west porch enclosed with solid walls and small regular windows (was open), south bay windows rebuilt as regular pairs both floors. Footprint remains too-small (main block only; porch/bays/portico beyond outline), anchor unverified.
Regression check: bay rhythm/heights otherwise unchanged, no invented
statue/spire/signage, windows regular in re-render. Saved
`rounds/stage-5.gltf` (= candidate), re-rendered `render.png` and viewed it.
Status remains **held** pending independent re-judge; quality scores above
are the unchanged stage-3 judge scores (see JUDGE.md). Index/county README
sync is coordinator's.

## Independent Re-Judge — stage-5, 2026-12-31 Iowa W3-12 (did not sculpt)

Agent: ce4e0cf6-c0e8-48e8-ab68-aa1b0f7e6745. Scores: massing/roof 3.0, openings/bays 3.5, features 3.0, materials/color 3.5, footprint fit 3.0; mean 3.20. Pass bar mean>=3.5, none<3, fit>=3: **HELD**. footprint_problem: too-small. publishable: false.

Stage-5 render vs NPS Aug 1991 south/west and north/east photos + Section 7: white-sided 2.5-storey block, enclosed south/west porch with small regular windows, projecting bay pairs, drive-through portico and chimney read, sash now regular, widow's walk correctly omitted. Empire/mansard roof still reads as overlapping grey slabs rather than clean two-tier mansard, four dormer gables with bullseyes/lattice are small and barely legible. Regression/detail: window regularity restored; bullseyes are windows, not finials. Largest discrepancy: mansard profile/gable legibility. Footprint too-small (127.6 m2 main block only), fit 3.0, anchor unverified.

README quality/status updated to this re-judge; index/county README sync is coordinator's.
