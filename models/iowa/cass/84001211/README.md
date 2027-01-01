---
nrhp_ref: '84001211'
name: Martin, S. F., House
state: iowa
county: Cass
city: Atlantic
address: 419 Poplar St.
gers_id: a9eafd82-2d3f-4839-8802-5ed47603769c
status: held
held_reason: "Below bar (mean 2.80) and footprint fit 2.0: matched footprint is a 46.7 m2 fragment of a large house; mansard still reads as broad slab, dormer vergeboard/bullseye detail barely legible."
footprint_problem: too-small
lon: -95.00273843
lat: 41.40638775
eave_height_m: 6.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84001211.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84001211.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84001211
quality:
  verdict: HELD
  score: 2.80
  mean: 2.80
  scores: {massing_roof: 3.0, openings_bays: 3.0, features: 3.0, materials_color: 3.0, footprint_fit: 2.0}
  footprint_fit: 2.0
  footprint_problem: too-small
  held_reason: "Below bar (mean 2.80) and footprint fit 2.0: matched footprint is a 46.7 m2 fragment of a large house; mansard still reads as broad slab, dormer vergeboard/bullseye detail barely legible."
  review_status: "independent re-judge stage-5 (did not sculpt), 2026-12-31 Iowa W3-12; agent ce4e0cf6-c0e8-48e8-ab68-aa1b0f7e6745"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -95.00273843
  lat: 41.40638775
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 010300000001000000050000005b3e37d92bc057c0b6b1231f05b444406cff14d82dc057c08c60884105b4444066fa25e22dc057c0040dece703b444401f99b3e32bc057c02e5e87c503b444405b3e37d92bc057c0b6b1231f05b44440
publishable: false
---

# 84001211 - Martin, S. F., House

Bespoke sculpt.py (no arguments, writes candidate.gltf beside itself; clean
final script). Rounds: rounds/stage-1.gltf (massing), stage-2.gltf
(+openings/features), stage-3.gltf (+materials/refinement = candidate).
render.png via pipeline/render_gltf_png.py, compared with nomination photos.
No generic generator, no photo textures. Mapillary not needed (NPS photos
sufficient). Status: **held**, verdict **HELD** (independent judge, did not sculpt, 2026-12-31 Iowa W3-12). Held_reason: Below bar (mean 2.80) and footprint fit 2.0: matched footprint is a 46.7 m2 fragment of a large house; mansard is flattened, enclosed 1915/1938 porch shown open, dormer vergeboard/bullseye detail weak.

## Evidence (nomination Section 7 read; photos viewed)

c.1873-74 Second Empire/Gothic/Italianate eclectic, rectangular plan with centred broad south wing/bay, mansard slate roof (four-storey tower removed above eaves by 1938), light trim vs darker clapboard, wrap-around porch south+east (deeper 1915 replacement, later enclosed), paired/single narrow windows with corner blocks, paired eave brackets, steep Gothic dormers with vergeboard/bullseye windows, chimneys with decorative caps. Photos: undated/1915 with tower; March 1983 main (east) facade and SW view show tower gone, hipped/mansard roof, enclosed porch, tall chimneys. Modelled in nomination-era (1983) state, tower NOT rebuilt.

## Match decision

Top candidate a9eafd82 is only a 46.7 m2 ML fragment (10.4x5.0 m strip) of a large house; neighbouring candidates are other fragments/neighbours. House modelled at plausible full size centred near NRHP point (u -6..8, v 0..10 plus south bay/porch), extending well beyond the fragment. Candidate score 37.3, dist 2.7 m, area
46.7 m2. footprint_problem: **too-small**. Anchor unverified.

## Stages

1. Massing per evidence above.
2. Openings/features per evidence above.
3. Materials/refinement: foundation/cornice/trim bands, palette wall
[0.88, 0.85, 0.78, 1], roof [0.32, 0.32, 0.35, 1], accent [0.45, 0.3, 0.22, 1], texture clapboard.
Eave 6.2 m, total 9.4 m (photo proportion).

## Gaps

Footprint is a fragment - true outline/placement unverified; dimensions estimated from photos; porch enclosure state and dormer count approximate; original tower omitted per 1938 removal.

## Stage 5 fix round (2026-12-31, held pending re-judge)

Systemic stage-5 fix: regular rectangular windows emitted as single quads
(not centroid fan-triangles that the painter-sorted renderer overdrew as
irregular shards -- the judge's regular-window regression), sculptor centre
set to plan centre so outward offsets point out, openings/bands proud of
1.2 m wall panels, dark accent glazing with trim only as frame border.
Bespoke judge fixes: Steep two-tier Second Empire mansard (was broad flat slab; tower removed by 1938 NOT rebuilt), south+east wrap porch enclosed with solid walls and regular small windows (was open on posts), darker clapboard wall [0.60,0.56,0.48] vs light trim, Gothic dormers given vergeboard trim frames, bullseye discs and finials. Footprint remains too-small (46.7 m2 fragment), anchor unverified.
Regression check: bay rhythm/heights otherwise unchanged, no invented
statue/spire/signage, windows regular in re-render. Saved
`rounds/stage-5.gltf` (= candidate), re-rendered `render.png` and viewed it.
Status remains **held** pending independent re-judge; quality scores above
are the unchanged stage-3 judge scores (see JUDGE.md). Index/county README
sync is coordinator's.

## Independent Re-Judge — stage-5, 2026-12-31 Iowa W3-12 (did not sculpt)

Agent: ce4e0cf6-c0e8-48e8-ab68-aa1b0f7e6745. Scores: massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.0, footprint fit 2.0; mean 2.80. Pass bar mean>=3.5, none<3, fit>=3: **HELD**. footprint_problem: too-small. publishable: false.

Stage-5 render vs NPS photos (1915 tower; Mar 1983 east/SW, tower gone) + Section 7: tower correctly not rebuilt, enclosed south+east wrap porch now solid with regular windows, sash regular, capped chimneys and Gothic dormers present. But steep Second Empire mansard still reads as a broad dark slab, dormer vergeboard/bullseye/finials barely legible at render scale, paired eave brackets absent. Regression/detail: window regularity restored, no statue/spire confusion. Largest discrepancy: mansard steepness/profile. Footprint too-small (46.7 m2 fragment; house extends well beyond it), anchor unverified.

README quality/status updated to this re-judge; index/county README sync is coordinator's.
